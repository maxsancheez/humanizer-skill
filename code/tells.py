#!/usr/bin/env python3
"""Flag AI-writing tells and measure the rhythm metrics from the humanizer skill.

Two kinds of output per file:
  1. Phrase and structure hits, each quoted, so you can fix them.
  2. Style metrics a word list can't give you: sentence-length spread,
     And/But/So openers, punctuation variety, colon and bold density.

It finds patterns. It can't tell you whether a person wrote the text, and it
knows nothing about watermarks. Markdown code blocks, tables, link targets and
the Sources section are skipped.

Usage:
    python3 tells.py FILE [FILE ...]
    cat draft.txt | python3 tells.py -
"""
import re
import statistics
import sys
from collections import Counter

W = r"[^.?!\n]"  # stay inside one sentence

# (category, label, regex). Case-insensitive.
PATTERNS = [
    # Rhetorical tics
    ("rhetorical", "not just X, but Y", rf"\bnot (?:just|only|merely|simply)\b{W}{{1,80}}?\bbut\b"),
    ("rhetorical", "it's not X, it's Y", rf"\b(?:it|this|that)(?:'s| is) not\b{W}{{1,60}}?[,;.]\s*(?:it|this|that)(?:'s| is)\b|\bisn'?t (?:that|about)\b{W}{{1,60}}[.;]\s*it'?s (?:that|about)\b"),
    ("rhetorical", "here's ... setup", r"\bhere'?s (?:the|what|why|how|where)\b"),
    ("rhetorical", "the real question / whole point", r"\bthe real (?:question|story|answer|issue)\b|\b(?:that'?s|is) the (?:whole|entire) (?:point|trick)\b"),
    ("rhetorical", "turns out", r"(?:^|[.!?]\s+)(?:it )?turns out\b"),
    ("rhetorical", "sit with that / worth naming", r"\b(?:sit with that|you already know|that'?s not nothing|worth naming|let that sink in)\b"),
    ("rhetorical", "punchline / don't take my word", r"\b(?:don'?t take my word for it|the punchline is)\b"),
    ("rhetorical", "X is dead", r"\b\w+ (?:is|isn'?t) dead\b"),
    ("rhetorical", "whether you're X or Y", r"\bwhether you'?re\b"),
    # Corrective framing and hedging (mid-2026 on)
    ("framing", "rather than", r"\brather than\b"),
    ("framing", "does not establish / not to be confused", r"\bdoes(?:n'?t| not) (?:by itself )?establish\b|\bshould(?:n'?t| not) be confused with\b"),
    ("framing", "inflated significance", r"\b(?:pivotal|key|significant|crucial|vital) (?:moment|role|shift|turning point)\b|\breflects? (?:a )?broader\b|\bbroader (?:implications|trend|shift)s?\b|\b(?:lasting|enduring|indelible) (?:legacy|mark|impact)\b"),
    ("framing", "tidy ending", r"(?:^|[.!?]\s+)(?:ultimately|in short|overall|in conclusion|in summary|all in all),"),
    # Vocabulary
    ("vocabulary", "2023-25 AI word", r"\b(?:delve[sd]?|delving|tapestry|meticulous(?:ly)?|pivotal|intricate|interplay|underscor(?:e|es|ed|ing)|garner(?:s|ed)?|bolster(?:s|ed)?|vibrant|bustling|multifaceted|seamless(?:ly)?|ever-evolving|myriad|plethora|realm|testament|showcas(?:e|es|ed|ing)|foster(?:s|ed|ing)?|leverag(?:e|es|ed|ing)|navigat(?:e|es|ing)|landscape)\b"),
    ("vocabulary", "2026 intensifier", r"\b(?:genuine(?:ly)?|honestly|truly|simply|essentially|roughly|plenty of|quietly|meaningfully|importantly|notably|crucial(?:ly)?)\b"),
    ("vocabulary", "Claude idiom", r"\bload[- ]bearing\b|\bsubstrate\b|\bthe shape of\b|\bin tension with\b|\bdoing (?:a lot of|real|heavy) (?:work|lifting)\b|\bearns? (?:its|their) (?:place|keep)\b|\bsurfac(?:es|ed|ing) (?:the|a|an)\b"),
    ("vocabulary", "copula avoidance", r"\b(?:serves|stands|functions|operates) as an?\b|\bboasts? an?\b"),
    ("vocabulary", "it's important/worth noting", r"\b(?:it'?s|it is) (?:important|worth) (?:to note|noting)\b|\bit should be noted\b|\bworth noting\b"),
    ("vocabulary", "fast-paced world", r"\bin today'?s (?:fast-paced|digital|modern) world\b"),
    ("vocabulary", "unnamed authority", r"\b(?:experts|studies|research(?:ers)?) (?:say|argue|suggest|show)s?\b"),
    ("vocabulary", "challenges remain", r"\b(?:despite these challenges|challenges remain|remains to be seen|only time will tell)\b"),
    ("vocabulary", "promo boilerplate", r"\b(?:nestled in|in the heart of|hidden gem|breathtaking|stunning|game[- ]chang(?:er|ing))\b"),
    ("vocabulary", "performative honesty", r"\b(?:let'?s be honest|let me be honest|I won'?t pretend|to be clear)\b|(?:^|[.!?]\s+)(?:honestly|look),"),
    ("vocabulary", "service voice / leftovers", r"\bI hope this helps\b|\bgreat question\b|\blet me know if\b|\bas an AI\b|\bknowledge cutoff\b|\butm_\w+=|oaicite"),
    # Punctuation
    ("punctuation", "em dash", r"—"),
    ("punctuation", "curly quote", r"[“”‘’]"),
]
COMPILED = [(c, l, re.compile(p, re.I | re.M)) for c, l, p in PATTERNS]
SENT_SPLIT = re.compile(r"(?<=[.!?])[\"')\]]*\s+(?=[A-Z0-9\"'(])")


def prose_of(text):
    """Markdown to plain prose: drop code, tables, link targets, sources."""
    text = re.split(r"\n#+\s*(?:sources|references|fuentes)\b", text, flags=re.I)[0]
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    text = re.sub(r"`[^`\n]*`", "CODE", text)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"<[^>\n]+>", " ", text)
    lines = [l for l in text.splitlines() if not l.lstrip().startswith("|")]
    return "\n".join(lines)


def sentences_of(prose):
    body = []
    for line in prose.splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        s = re.sub(r"^(?:[-*]|\d+\.|>)\s+", "", s)
        body.append(s)
    joined = " ".join(body)
    return [s.strip() for s in SENT_SPLIT.split(joined) if len(s.split()) >= 3]


def structure_tells(prose, sents):
    hits = []
    for a, b in zip(sents, sents[1:]):
        if a.endswith("?") and b.endswith("?"):
            hits.append(("structure", "back-to-back questions", a[:60]))
    firsts = [re.sub(r"[^a-z']", "", s.split()[0].lower()) for s in sents]
    for i in range(len(firsts) - 2):
        if firsts[i] and firsts[i] == firsts[i + 1] == firsts[i + 2]:
            hits.append(("structure", "3 sentences, same opener", firsts[i]))
    for m in re.finditer(r":\s*[^,:.\n]{1,40},\s*[^,:.\n]{1,40},\s*(?:and|or\s+)?[^,:.\n]{1,40}\.", prose):
        hits.append(("structure", "colon + triad", m.group(0)[:60]))
    for m in re.finditer(r",\s+(?:highlighting|underscoring|emphasizing|showcasing|reflecting|ensuring|fostering|contributing to|making it|allowing|enabling|leading to)\b[^.]*\.", prose, re.I):
        hits.append(("structure", "participle tail", m.group(0)[:60]))
    for m in re.finditer(r"(?:^|[.!?]\s+)(?:The|But the|Its?)\s+\w+\s+(?:didn'?t|doesn'?t|wasn'?t|isn'?t|won'?t|can'?t)\.", prose):
        hits.append(("structure", "stranded auxiliary", m.group(0).strip(". ")[:60]))
    for m in re.finditer(r"(?:^|[.!?]\s+)([A-Z][a-z]+\.\s+[A-Z][a-z]+\.\s+[A-Z][a-z]+\.)", prose):
        hits.append(("structure", "three-fragment run", m.group(1)))
    for m in re.finditer(r"^\s*[-*]\s+\*\*[^*]+\*\*\s*[:.]", prose, re.M):
        hits.append(("structure", "bold lead-in bullet", m.group(0).strip()[:50]))
    small = {"a", "an", "the", "and", "or", "of", "to", "in", "on", "for", "vs", "vs."}
    for m in re.finditer(r"^#{1,4}\s+(.+)$", prose, re.M):
        words = [w for w in m.group(1).split() if w[0].isalpha()]
        caps = [w for w in words[1:] if w.lower() not in small]
        if len(caps) >= 2 and all(w[0].isupper() for w in caps):
            hits.append(("structure", "Title Case heading", m.group(1)[:50]))
    return hits


def metrics(prose, sents):
    words = len(re.findall(r"\b[\w']+\b", prose))
    lens = [len(s.split()) for s in sents]
    m = {"words": words, "sentences": len(sents)}
    if len(lens) >= 5:
        mean = statistics.mean(lens)
        m["mean_len"] = mean
        m["cv"] = statistics.pstdev(lens) / mean if mean else 0
    m["abs_open"] = sum(1 for s in sents if re.match(r"(?:And|But|So)\b", s)) / max(len(sents), 1)
    per_k = 1000 / max(words, 1)
    m["colons_per_k"] = len(re.findall(r":(?!//)", prose)) * per_k
    m["bold_per_k"] = len(re.findall(r"\*\*[^*\n]+\*\*", prose)) * per_k
    m["parens_per_k"] = len(re.findall(r"\(", prose)) * per_k
    m["semis_per_k"] = len(re.findall(r";", prose)) * per_k
    return m


def metric_warnings(m):
    out = []
    if "cv" in m and m["cv"] < 0.45:
        out.append(f"sentence lengths are uniform (CV {m['cv']:.2f}; human prose usually 0.5+)")
    if m["sentences"] >= 20 and m["abs_open"] < 0.04:
        out.append(f"only {m['abs_open']:.0%} of sentences start with And/But/So (people: ~4-12%)")
    if m["words"] >= 400 and m["parens_per_k"] + m["semis_per_k"] < 1:
        out.append("punctuation is all commas and periods (no parentheses or semicolons)")
    if m["colons_per_k"] > 8:
        out.append(f"{m['colons_per_k']:.1f} colons per 1,000 words (AI drafts ~9.6, people ~3.8)")
    if m["bold_per_k"] > 4:
        out.append(f"{m['bold_per_k']:.1f} bold phrases per 1,000 words")
    return out


def report(name, text, quiet=False):
    prose = prose_of(text)
    sents = sentences_of(prose)
    hits = []
    for cat, label, rx in COMPILED:
        for mt in rx.finditer(prose):
            hits.append((cat, label, mt.group(0).strip(" .?!\n")))
    hits += structure_tells(prose, sents)
    m = metrics(prose, sents)
    warns = metric_warnings(m)
    per_k = 1000 * len(hits) / max(m["words"], 1)
    print(f"== {name}: {m['words']} words, {len(hits)} tells ({per_k:.1f} per 1,000 words)")
    if not quiet:
        for cat, label, phrase in hits:
            print(f"  [{cat:<11}] {label:<32} \"{phrase}\"")
    if "cv" in m:
        print(f"  metrics: {m['sentences']} sentences, mean {m['mean_len']:.1f} words, CV {m['cv']:.2f}, "
              f"And/But/So {m['abs_open']:.0%}, per 1k words: colons {m['colons_per_k']:.1f}, "
              f"bold {m['bold_per_k']:.1f}, parens {m['parens_per_k']:.1f}, semicolons {m['semis_per_k']:.1f}")
    for w in warns:
        print(f"  WARN {w}")
    by_cat = Counter(c for c, _, _ in hits)
    if by_cat:
        print("  by category:", ", ".join(f"{k} {v}" for k, v in sorted(by_cat.items())))
    print()
    return len(hits) + len(warns)


def main(argv):
    args = [a for a in argv[1:] if a != "-q"]
    quiet = "-q" in argv
    if not args:
        print(__doc__)
        return 2
    total = 0
    for path in args:
        text = sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()
        total += report(path, text, quiet)
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
