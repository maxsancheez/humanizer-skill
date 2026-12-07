# AI writing tells, December 2026

The catalogue behind `SKILL.md`. Each tell is weak on its own. Readers and detectors decide on clusters, so the goal is to remove clusters, not to obsess over single words. Refresh this file every few months: the vocabulary drifts with each model release, while content and rhythm tells change slowly.

## What the evidence says about detection

- **Expert readers.** Annotators who use LLMs often for writing classified 300 nonfiction articles; a majority vote of five misjudged one. They relied on AI vocabulary but also on formality, originality and clarity, and they held up against paraphrasing and humanizer tools better than most automatic detectors [1].
- **Grammar, not just words.** Instruction-tuned models write in a denser, noun-heavy style across genres, even when asked for fiction or TV scripts. GPT-4o used present participial clauses at 5.3 times the human rate, "that" clauses as subjects 2.6 times, nominalizations 2.1 times and phrasal coordination 1.9 times [2].
- **Vocabulary drift.** Excess "style words" in 14M+ PubMed abstracts spiked in 2024 ("delves" 28 times the expected rate) [3]. Those words have since faded: "delve" dropped sharply in 2025, and current models have new favorites [4][5].
- **2026 newspaper-scale study.** The Economist compared 55,940 sentences from ChatGPT, Claude, Gemini and Grok with journalism and novels. Old tells (em dashes, "delve") no longer separate well; only Claude used more em dashes than human writers in their sample. What does separate: less varied punctuation (fewer commas, semicolons, parentheses), "and" as the most overused word, more long words and nominalizations, "not X but Y", three-fragment runs, and blocks of similar-length sentences [6][7].
- **Claude-specific data.** Zavus (a vendor, so weigh accordingly) rewrote 7,554 human passages and drafted 1,177 pieces with 2026 models. Claude Opus 5.5 used almost no em dashes (0.10 per 1,000 words) but leaned on "plenty of", "isn't", "roughly" and "genuinely". Claude's rewrites had the flattest sentence rhythm (CV 0.56 vs 0.65 for the human originals) and started only 5.0% of sentences with And/But/So vs 12.0% for the humans. AI drafts used 2.5 times as many colons and far more bold, headers and bullets [5].
- **Humanizer tools.** Pangram reports above 90% detection on every commercial humanizer it tested, and notes that the more fluent the humanizer, the easier it is to catch [8]. Independent tests found Pangram unreliable under about 200 to 250 words [9].
- **Self-correction fails.** Asking a model to check its own text against a list mostly swaps in different tells, and long pieces drift back to default style [5].

## Watermarks

- Anthropic signed the EU Code of Practice on Transparency of AI-Generated Content (July 2026). Claude models launched on or after August 2, 2026 watermark generated text; older models are being added. It applies in every Claude product, worldwide [10][11].
- The method is a version of SynthID-Text [12]: the random choice between equally good next words is seeded by a secret key and the preceding words. Readers can't see it; there are no hidden characters.
- It persists through copy and paste and some editing. It weakens with heavy editing, paraphrase or translation by something else, and short passages carry too little signal. Factual sentences and code carry less of it because there are fewer free choices. A full rewrite where every word is replaced removes it [10][11].
- A translation or rewrite by Claude carries a fresh watermark, because Claude chose every word. Light proofreading of human text carries little.
- Detection is a private preview for regulators, media, fact-checkers, independent researchers, educational organizations and some enterprises [11].
- Practical consequence: no Claude skill or prompt can produce text that is clean of Claude's watermark. Only human re-authoring does. Be honest about that.

## Layer 1: content

| Tell | What it looks like | Fix |
|---|---|---|
| Pathological completeness | Every angle covered with equal weight; never "I only found two" | Cut coverage paragraphs; let the interesting part take the space |
| No insider detail | Nothing about why the writer cared, what surprised them, what went wrong | Ask the user; use real numbers and names from the sources |
| Generic examples | "A small business might use this to..." | Name a real case from the sources, or cut |
| Stance-free hedging | "may", "can help", "it depends", "based on available information" | Say what the evidence supports; say plainly what's unknown |
| Corrective framing (mid-2026 on) | "X rather than Y", "does not by itself establish", "should not be confused with" | State X. Drop the strawman |
| Inflated significance | "pivotal moment", "reflects broader trends", "lasting legacy" | Cut or replace with the concrete consequence |
| Tidy endings | Summary paragraph, repeated takeaways, upbeat closer, "Ultimately," | End when the content ends |
| Sycophancy and service voice | "Great question", "I hope this helps", "let me know if" | Delete |

## Layer 2: structure

- Bold inside prose; bullets with bold lead-ins and colons; headings everywhere; Title Case headings; tiny tables [4][5].
- Negative parallelism in all forms: "not just X, but Y", "it's not X, it's Y", "it isn't that X. It's that Y", "no X, no Y, just Z" [4].
- Rule of three by reflex; escalating tricolon; three-fragment runs [4][6].
- Colon-led sentences as a default ("The catch:", "The upshot:", "Result:").
- Concession-then-"But" pivot paragraphs, stamped out repeatedly.
- Stranded auxiliary contrasts ("The tool died. The data didn't.").
- One-line "zinger" paragraphs.
- Uniform paragraph size.
- Section titles that announce the template: "The claim vs. reality", "Deep dive", "Takeaways", "Key insights", "Challenges and future outlook".

## Layer 3: rhythm and grammar

- Narrow sentence-length band (low CV). Also the "metronome": long, long, short, repeated. Unevenness is the human signal [5][6].
- Present participle clauses and ", -ing" tails: highlighting, underscoring, ensuring, reflecting, showcasing, fostering, contributing to [2][4].
- Nominalizations: implementation, utilization, consideration, development, where a verb works [2].
- "That" clauses as subjects ("That X matters is clear") [2].
- Copula avoidance: serves as, stands as, functions as, represents, marks, boasts, features [4].
- Elegant variation: renaming the same thing three ways to avoid repeating a word (older models, still seen) [4].
- Few And/But/So sentence openers in Claude text [5].
- Human syntax markers that models under-use: simple is/has sentences, plain verbs (wrote, used, tried), superlatives ("the only", "the first"), qualifiers (very, perhaps, tends to), and slightly wordy bits like "the fact that" [4].

## Layer 4: punctuation

- Em dashes: still common in many models, near zero in current Claude [5]. Max bans them.
- Over-sanitized punctuation: commas and periods only. After models were trained off em dashes, punctuation variety dropped, and that became a tell [4][6].
- Colons: about 2.5 times the human rate in AI drafts [5].
- Curly quotes in plain-text contexts (ChatGPT, DeepSeek; not usually Claude or Gemini) [4].
- Emoji as bullets or heading decoration.

## Layer 5: vocabulary by era

Take these literally; synonyms aren't implicated [4].

- **2023 to mid-2024 (GPT-4):** additionally, boasts, bolstered, crucial, delve, emphasizing, enduring, garner, intricate, interplay, key, landscape, meticulously, pivotal, underscore, tapestry, testament, valuable, vibrant [4].
- **Mid-2024 to mid-2025 (GPT-4o):** align with, bolstered, crucial, emphasizing, enhance, enduring, fostering, highlighting, pivotal, showcasing, underscore, vibrant [4].
- **Mid-2025 to mid-2026 (GPT-5):** emphasizing, enhance, highlighting, showcasing [4].
- **Mid-2026 on (GPT-6, Wikipedia flags the source as uncertain):** challenge, clearer, dependable, echoed, foster, leverage, matters, multifaceted, practical, prioritize, quietly, steady, universally [4].
- **2026 rewrites and drafts, all models (vendor data):** genuinely 12.5x when rewriting, roughly 7.7x, plenty of 7.2x, essentially 7.1x, truly 5.4x, honestly 5.3x (8.3x in drafts), simply 4.7x, rather than 3.7x to 4.3x, crucial, navigate; "whether you're" 7.1x and "here's" 3.9x in drafts [5].
- **Claude, from readers:** genuinely, quietly, load-bearing, substrate, surface (verb), "the shape of", "in tension with", meaningfully, importantly, "the real question is", "here's the thing" [13][14]. Anthropic itself names "this isn't [X], it's [Y]" and "quietly" as tells detectors look for [10].
- **Words that are *not* good tells:** however, thus, hence, nuanced, comprehensive, utilize, moreover (people use them at similar rates) [5][13].

## What not to do

- Don't introduce typos, slang or "errors" to look human. Detectors and readers both catch junk, and it hurts credibility with academics [8].
- Don't run text through a chain of paraphrasers; fluency drops and Pangram-type detectors still catch most of it [8].
- Don't over-apply one fix everywhere (every paragraph ending on a short sentence, every sentence starting with "And"). A uniformly applied fix is a new tell.
- Don't claim the result is undetectable.

## Sources

1. Russell, Karpinska & Iyyer (2025), "People who frequently use ChatGPT for writing tasks are accurate and robust detectors of AI-generated text", ACL 2025. https://arxiv.org/abs/2501.15654
2. Reinhart et al. (2025), "Do LLMs write like humans? Variation in grammatical and rhetorical styles", PNAS 122(8). https://doi.org/10.1073/pnas.2422455122
3. Kobak et al. (2025), "Delving into LLM-assisted writing in biomedical publications through excess vocabulary", Science Advances. https://doi.org/10.1126/sciadv.adt3813
4. Wikipedia, "Signs of AI writing" and its Style subpage (accessed Dec 7, 2026). https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing
5. Zavus, "Signs of AI writing: the 2026 list" (Nov 2026; vendor study of 7,554 rewrites and 1,177 drafts). https://zavus.ai/guides/signs-of-ai-writing/
6. The Economist, "How to spot AI writing" (Jul 30, 2026). https://www.economist.com/culture/2026/07/30/how-to-spot-ai-writing
7. Gregory Heller's summary of the Economist study (LinkedIn, Aug 2026), used for figures behind the paywall. https://www.linkedin.com/posts/gregoryheller_the-old-tells-for-ai-writing-dont-apply-activity-7490816442993668097-yas0
8. Pangram, "How well does Pangram perform on humanizers?" (Aug 2025). https://www.pangram.com/blog/humanizers-aug-25
9. "Pangram (AI detection software) can be evaded", LessWrong (2026). https://www.lesswrong.com/posts/hrpQxfYvF6CBGWfJX/pangram-ai-detection-software-can-be-evaded
10. Anthropic, "How Claude's text watermarking works" (Aug 14, 2026; updated Sep 1). https://www.anthropic.com/news/claude-text-watermark
11. Claude Help Center, "How Claude marks AI-generated content". https://support.claude.com/en/articles/16266773-how-claude-marks-ai-generated-content
12. Dathathri et al. (2024), "Scalable watermarking for identifying large language model outputs", Nature. https://www.nature.com/articles/s41586-024-08025-4
13. r/ClaudeAI, "I pulled ~90,000 Reddit posts about what makes writing 'sound like AI'" (2026), and its comments. https://www.reddit.com/r/ClaudeAI/comments/1ucpw87/
14. r/ClaudeAI, "What are some common giveaways of Claude AI writing?" (2026). https://www.reddit.com/r/ClaudeAI/comments/1vonba5/
