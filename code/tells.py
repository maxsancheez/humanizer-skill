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
    python3 tells.py -q FILE                    # summary and metrics only
    python3 tells.py --compare ORIGINAL REWRITE # also check the rewrite for
                                                # drift toward LLM register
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
    # Syntactic templates writers cut most (Chakrabarty et al. 2025, LAMP corpus)
    ("template", "a mix of X and Y", r"\b(?:a|an|the) (?:mix|blend|sense|pang|flicker|wave|surge|hint|wash|swirl|knot|mixture|tangle) of \w+(?: \w+)? (?:and|or)\b"),
    ("template", "the weight/fabric of", r"\bthe (?:weight|fabric|tapestry|rhythm|hum|dance|texture|architecture) of\b"),
    ("template", "not X, not Y, just Z", r"\bnot \w+, not \w+[,.;:]? (?:just|only|but)\b"),
    ("template", "even X. maybe especially X", r"\bmaybe (?:especially|even|most of all)\b"),
    # Performed hesitancy: uncertainty in form, no stated source of doubt (Bakhshi 2026)
    ("hedging", "performed hesitancy", r"\b(?:deeply|incredibly|highly) nuanced\b|\bno (?:easy|simple) answers?\b|\bno one-size-fits-all\b|\bit (?:all )?depends on how (?:one|you|we) defines?\b|\bfrom a certain (?:perspective|point of view)\b|\bcomplex interplay\b|\bmore complex than (?:it )?(?:seems|appears|first appears)\b|\bthe answer is (?:rarely|never) simple\b"),
    # Punctuation
    ("punctuation", "em dash", r"—"),
    ("punctuation", "curly quote", r"[“”‘’]"),
]
COMPILED = [(c, l, re.compile(p, re.I | re.M)) for c, l, p in PATTERNS]

# Weak signals: things people also write. Rate per 1,000 words in 41,600 words of
# pre-2022 Paul Graham essays (see references/tells-2026.md, "Calibration").
# A weak label only counts as a tell when its density is over 3x that baseline.
WEAK = {
    "em dash": 1.37, "2026 intensifier": 1.10, "back-to-back questions": 0.74,
    "2023-25 AI word": 0.50, "rather than": 0.36, "not just X, but Y": 0.29,
    "3 sentences, same opener": 0.19, "Claude idiom": 0.14, "curly quote": 2.0,
}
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


FUNCTION_WORDS = set("""a about above after again against all am an and any are as at be because been before
being below between both but by can could did do does doing down during each few for from further had has
have having he her here hers herself him himself his how i if in into is it its itself just me more most my
myself no nor not now of off on once only or other our ours ourselves out over own same she should so some
such than that the their theirs them themselves then there these they this those through to too under until
up very was we were what when where which while who whom why will with would you your yours yourself""".split())
CONTRACTION = re.compile(r"\b\w+'(?:s|t|re|ve|ll|d|m)\b", re.I)
FIRST_PERSON = re.compile(r"\b(?:I|me|my|mine|myself|we|us|our|ours)\b")


def style_profile(prose):
    """Register markers that LLM rewriting pushes in one direction (van Nuenen 2026)."""
    toks = re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)?", prose)
    n = max(len(toks), 1)
    lower = [w.lower() for w in toks]
    win = 50
    if len(lower) > win:
        mattr = statistics.mean(len(set(lower[i:i + win])) / win for i in range(len(lower) - win + 1))
    else:
        mattr = len(set(lower)) / n
    per_k = 1000 / n
    return {
        "word_len": statistics.mean(len(w) for w in toks) if toks else 0,
        "mattr": mattr,
        "func_ratio": sum(1 for w in lower if w in FUNCTION_WORDS) / n,
        "contractions_k": len(CONTRACTION.findall(prose)) * per_k,
        "first_person_k": len(FIRST_PERSON.findall(prose)) * per_k,
        "commas_k": prose.count(",") * per_k,
        "dashes_k": len(re.findall(r"—|–| - ", prose)) * per_k,
        "tricolon_k": len(re.findall(r"\b[\w'-]+(?: [\w'-]+){0,3}, [\w'-]+(?: [\w'-]+){0,3},? (?:and|or) [\w'-]+", prose)) * per_k,
    }


def drift_warnings(orig, new):
    """Directions LLM rewrites move in; a humanizing edit should not move this way."""
    out = []
    def pct(k):
        return (new[k] - orig[k]) / orig[k] if orig[k] else (1.0 if new[k] else 0.0)
    if pct("word_len") > 0.04:
        out.append(f"mean word length rose {pct('word_len'):+.0%} (LLM rewrites inflate it ~8%)")
    if pct("mattr") > 0.04:
        out.append(f"vocabulary variety rose {pct('mattr'):+.0%}: repeat the plain word instead of cycling synonyms")
    if pct("func_ratio") < -0.04:
        out.append(f"function-word share fell {pct('func_ratio'):+.0%} (prose got denser and more nominal)")
    if orig["contractions_k"] >= 3 and pct("contractions_k") < -0.2:
        out.append(f"contractions fell {pct('contractions_k'):+.0%}")
    if orig["first_person_k"] >= 5 and pct("first_person_k") < -0.15:
        out.append(f"first-person pronouns fell {pct('first_person_k'):+.0%}: keep the writer in the text")
    if pct("commas_k") > 0.3:
        out.append(f"commas rose {pct('commas_k'):+.0%} (LLM rewrites add ~67%)")
    if new["dashes_k"] > orig["dashes_k"]:
        out.append("dashes were added")
    if new["tricolon_k"] > orig["tricolon_k"] * 1.3 and new["tricolon_k"] - orig["tricolon_k"] > 2:
        out.append(f"three-item lists rose from {orig['tricolon_k']:.1f} to {new['tricolon_k']:.1f} per 1k words")
    return out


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
    m.update(style_profile(prose))
    return m


def metric_warnings(m):
    out = []
    if "cv" in m and m["cv"] < 0.45:
        out.append(f"sentence lengths are uniform (CV {m['cv']:.2f}; human prose usually 0.5+)")
    if m["sentences"] >= 20 and m["abs_open"] < 0.04:
        out.append(f"only {m['abs_open']:.0%} of sentences start with And/But/So (essays 12-20%, reference prose 0-6%)")
    if m["words"] >= 400 and m["parens_per_k"] + m["semis_per_k"] < 1:
        out.append("punctuation is all commas and periods (no parentheses or semicolons)")
    if m["colons_per_k"] > 8:
        out.append(f"{m['colons_per_k']:.1f} colons per 1,000 words (AI drafts ~9.6, people ~3.8)")
    if m["words"] >= 300 and m["tricolon_k"] > 4:
        out.append(f"{m['tricolon_k']:.1f} three-item 'X, Y and Z' lists per 1,000 words (human essays 0.5-2.4)")
    if m["words"] >= 300 and m["mattr"] > 0.86:
        out.append(f"vocabulary variety MATTR {m['mattr']:.2f} (human essays 0.77-0.83): repeat plain words")
    if m["words"] >= 300 and m["func_ratio"] < 0.40:
        out.append(f"function words only {m['func_ratio']:.0%} (human essays 43-51%): prose is noun-heavy")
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
    kper = 1000 / max(m["words"], 1)
    weak_counts = Counter(l for _, l, _ in hits if l in WEAK)
    dense = {l for l, n in weak_counts.items() if n >= 3 and n * kper > 3 * WEAK[l]}
    strong = [h for h in hits if h[1] not in WEAK]
    n_tells = len(strong) + len(dense)
    print(f"== {name}: {m['words']} words, {n_tells} tells ({n_tells * kper:.1f} per 1,000 words); "
          f"{sum(weak_counts.values())} weak signals")
    if not quiet:
        for cat, label, phrase in hits:
            tag = "" if label not in WEAK else (" (weak, dense)" if label in dense else " (weak)")
            print(f"  [{cat:<11}] {label + tag:<40} \"{phrase}\"")
    for l in sorted(dense):
        warns.append(f"'{l}' at {weak_counts[l] * kper:.1f} per 1k words (human essays ~{WEAK[l]:.1f})")
    if "cv" in m:
        print(f"  metrics: {m['sentences']} sentences, mean {m['mean_len']:.1f} words, CV {m['cv']:.2f}, "
              f"And/But/So {m['abs_open']:.0%}, per 1k words: colons {m['colons_per_k']:.1f}, "
              f"bold {m['bold_per_k']:.1f}, parens {m['parens_per_k']:.1f}, semicolons {m['semis_per_k']:.1f}")
    print(f"  register: word length {m['word_len']:.2f}, MATTR {m['mattr']:.2f}, function words {m['func_ratio']:.0%}, "
          f"per 1k: contractions {m['contractions_k']:.1f}, first person {m['first_person_k']:.1f}, "
          f"commas {m['commas_k']:.1f}, dashes {m['dashes_k']:.1f}, three-item lists {m['tricolon_k']:.1f}")
    for w in warns:
        print(f"  WARN {w}")
    by_cat = Counter(c for c, _, _ in strong)
    if by_cat:
        print("  strong by category:", ", ".join(f"{k} {v}" for k, v in sorted(by_cat.items())))
    print()
    return n_tells + len(warns)


def compare(orig_path, new_path, quiet):
    orig_text = open(orig_path, encoding="utf-8").read()
    new_text = open(new_path, encoding="utf-8").read()
    total = report(new_path, new_text, quiet)
    drift = drift_warnings(style_profile(prose_of(orig_text)), style_profile(prose_of(new_text)))
    print(f"== drift from {orig_path} to {new_path}")
    if not drift:
        print("  no drift toward LLM register")
    for d in drift:
        print(f"  DRIFT {d}")
    print()
    return total + len(drift)


def main(argv):
    args = [a for a in argv[1:] if a != "-q"]
    quiet = "-q" in argv
    if not args:
        print(__doc__)
        return 2
    if args[0] == "--compare":
        if len(args) != 3:
            print("usage: tells.py --compare ORIGINAL REWRITE")
            return 2
        return 1 if compare(args[1], args[2], quiet) else 0
    total = 0
    for path in args:
        text = sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()
        total += report(path, text, quiet)
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
