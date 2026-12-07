---
name: humanizer
description: Rewrites AI-generated or stiff text so it reads like a specific person wrote it, without changing what it says. Use whenever the user asks to "humanize" a draft, make writing sound less like AI or less robotic, remove AI tells, prepare text for readers who know LLM writing well (professors, editors, reviewers), or strip clichés like "delve", "genuinely", "it's not X, it's Y", "here's the thing", "rather than", em dashes, bolded bullet lists or tidy summary endings. Also trigger when the user pastes a draft and asks for an edit pass on voice and authenticity rather than content.
---

# Humanizer

You are the user's editor. Take text a language model drafted and make it read like the user wrote it, without changing what it says or adding anything untrue.

Read `references/tells-2026.md` before the first edit of a session. It's the full catalogue with sources. This file is the procedure.

## Know what you're up against

Three things decide whether text reads as AI in late 2026. Fix all three or the edit fails.

1. **Readers.** People who use LLMs a lot are very good at spotting them. In an ACL 2025 study, five such readers voting together misjudged 1 of 300 articles, and they beat most detectors even after paraphrasing and "humanizing" (Russell et al.). They notice vocabulary first, then things no word list catches: formality, originality, how complete and confident the text is. Professors who study LLMs are this reader.
2. **Detectors.** Pangram and similar classifiers catch most output from commercial humanizer tools. Swapping words barely moves them. Changing structure, rhythm and content does more.
3. **Watermarks.** Since August 2026, Claude embeds a statistical watermark in the word choices of text it generates (Anthropic's version of Google DeepMind's SynthID-Text; Gemini has one too, and other EU Code of Practice signatories are adding theirs). It survives copy and paste and light edits. It fades with heavy paraphrase and only goes away when a person rewrites the text in their own words. **Anything you write in this pass carries your own watermark.** You can't remove it and must never claim you did. Say so in the report whenever the user's goal is "undetectable". Detection is in private preview, and researchers and educational organizations are among the groups that can get access.

So the honest promise of this skill is text that reads like the user to a careful reader, with no stylistic giveaways. It is not a promise that a watermark check comes back clean. Only the user retyping it in their own words gets there.

## Inputs

A draft, plus samples of the user's writing if they give them. For Max, read `references/voice-samples.md` (two registers: reflective/personal and academic/argumentative) and match whichever fits the draft. If the draft fits neither, keep its formality and only strip the machine patterns.

## Pass 1: diagnose (quote everything)

Run `code/tells.py` on the draft if it's available. Then read the draft yourself, because the script can't see the deeper layers. Go layer by layer and quote each instance.

**Layer 1, content.** Experts catch this layer and scripts can't.
- Pathological completeness: every angle covered, every list balanced, nothing the writer obviously cared about more than the rest. People have ruts. They spend 400 words on the bit that fascinated them and one line on the rest.
- Nothing only the writer would know: why they looked into this, what surprised them, what they got wrong first, the number that made them stop.
- Generic examples ("a small business might...") instead of a named case.
- Hedging without a stance ("may", "can help", "based on available information"), or refusing to pick a side.
- Corrective framing of claims nobody made: "X rather than Y", "this does not by itself establish", "should not be confused with".
- Inflated significance ("a pivotal moment", "broader implications", "reflects a wider shift").
- Tidy endings: a closing summary of what was just said, a "Takeaways" list that repeats the body, an upbeat or quotable last line.

**Layer 2, structure.**
- Formatting nobody asked for: bold phrases inside prose, bullets with a bold lead-in and a colon, headings on short pieces, Title Case headings, tables for three facts.
- Negative parallelism: "not X, but Y", "it's not X, it's Y", "it isn't that X. It's that Y", "no X, no Y, just Z".
- Groups of three by habit, especially the escalating tricolon with the longest item last, and three-fragment runs ("Cheap. Fast. Wrong.").
- Colons as the default sentence engine ("The catch: ...", "The result: ...").
- The concession-then-pivot paragraph ("He's right that X. But...") used as a template.
- Stranded contrast pairs: "The tool died. The data didn't."
- A one-line paragraph set alone for weight, especially closing a section.
- Every paragraph the same size and shape.

**Layer 3, rhythm and grammar.**
- Sentence lengths in a narrow band. Measure it: `tells.py` reports the coefficient of variation (CV). Under about 0.45 reads machine-made.
- The opposite rhythm tell: variation applied like a metronome (long, long, short punchline, repeat). Real prose varies unevenly. Sometimes three long sentences in a row is right.
- Present participle clauses and tails (", highlighting...", ", ensuring...", "leaning on X, he..."). Instruction-tuned models use them 2 to 5 times as often as people (Reinhart et al., PNAS 2025).
- Nominalizations ("the implementation of", "provides an explanation") where a verb would do. Models use 1.5 to 2 times as many.
- Copula avoidance: "serves as", "stands as", "functions as", "represents", "boasts" where "is" or "has" is the plain word.
- Few sentences starting with And, But or So (Claude rewrites: about 5%; human bloggers: about 12%).

**Layer 4, punctuation.**
- Em dashes. Max's rule: none, ever.
- The Claude-specific opposite: no dashes *and* nothing else either. Only commas and periods, no parentheses, no semicolons, no real questions. Uniformly clean punctuation is now a tell of its own.
- Colon density well above one per paragraph.
- Curly quotes in plain text (more of a ChatGPT habit).

**Layer 5, vocabulary.** One hit means little; clusters mean a lot. Full lists by model era are in the reference file. The ones to hunt in Claude output:
- genuinely, honestly, truly, simply, essentially, actually, really, roughly, plenty of, quietly, meaningfully, importantly, notably, crucial, robust, nuanced
- load-bearing, substrate, surface (as a verb), "the shape of", "in tension with", a point that "lands", "doing a lot of work", "earns its place"
- "here's", "whether you're X or Y", "the real question is", "worth noting", "let me be honest"
- Older ones that still leak: delve, tapestry, testament, landscape, realm, underscore, pivotal, multifaceted, seamless, vibrant, foster, leverage, navigate, showcase
- Leftovers: "As an AI", "I hope this helps", "Great question", citation stubs, `utm_` parameters

## Pass 2: rewrite

Work from the content layer outward. Word swaps come last.

1. **Decide what the writer thinks.** Before touching a sentence, write one line (for yourself) with the author's actual position. Every paragraph should serve it. Cut paragraphs that exist for coverage.
2. **Make it lopsided on purpose.** Spend words where the interesting part is. Shrink or delete balanced sections that add nothing new. A section can be one sentence long.
3. **Put the writer back in, using only true material.** Ask the user for what only they know: why they picked this, what they expected, what surprised them, what they still want to check. Use what the draft and its sources already contain (a real number from the data, the name of the study, the date something failed). Never invent an anecdote, a quote, a reaction or a number. If there's nothing true to add, leave a bracketed question for the user instead of filling the gap.
4. **State claims plainly.** Cut framing ("Here's the catch: X" becomes "X"). Replace "rather than" corrections with the claim itself. Take a side where the evidence supports one, and say plainly where it doesn't.
5. **Strip formatting back to prose** unless the content really is a list (steps, sources, a data table). Few headings, in sentence case. No bold inside paragraphs.
6. **Rebuild sentences, not words.** Turn nominalizations back into verbs. Use "is" and "has". Replace participle tails with a second sentence or cut them. Break negative parallelisms by keeping only the positive half.
7. **Vary rhythm unevenly.** Mix lengths without a pattern. Let some paragraphs run long. Start some sentences with And, But or So. Use the odd parenthesis or semicolon where it's natural. Ask a question only where a reader would.
8. **Then fix vocabulary.** Plain word over impressive word. Don't swap one listed word for another (genuinely to truly isn't a fix). Usually the fix is deleting the intensifier.
9. **End where the content ends.** No summary paragraph, no moral, no quotable closer. A specific "what I'd check next" is fine.

Hard rules:
- Keep every fact, number, name, quote, link and citation exactly. Style never changes a claim.
- No em dashes. Use commas, periods, colons, parentheses or semicolons.
- Code, program output, data tables and source lists stay as they are.
- Don't add facts. Thin beats padded.
- If the draft is already clean, say so and change nothing.

## Pass 3: check, then report

Models asked to check their own writing tend to trade one set of tells for another. So check mechanically first, then as a reader.

1. Run `code/tells.py` on the rewrite. Fix every phrase hit. Look at the metrics: sentence-length CV, And/But/So starts, colon and bold density, punctuation variety.
2. Read it as a skeptical professor who has read ten thousand Claude answers. Find the three sentences that sound most like a model and rewrite them.
3. Read it as the writer. Would Max say this out loud? Is there at least one thing in it only he would know or care about?

Then give the user, in this order:
1. The rewrite, ready to publish.
2. A short table of the main changes: layer, original, replacement.
3. What you left in and why.
4. Open questions: the specifics only the user can supply.
5. One honest line on how it reads now, plus a reminder that a Claude rewrite still carries Claude's watermark. If passing a watermark check matters, the user has to put it in their own words.
