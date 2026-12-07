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

## What the 2025-26 studies add

These come from papers that looked at what readers, editors and classifiers actually react to, not from lists of words.

- **Experts edit the same things.** Professional writers edited LLM paragraphs, and their edits fell into seven groups: awkward word choice (28%), poor sentence structure (20%), unnecessary exposition (18%), clichés (17%), purple prose, lack of specificity and tense inconsistency. When the model was asked to fix its own paragraphs, it didn't get close to the human edits [15]. Templates like "a mix of X and Y", "a sense of" and "the weight of" are part-of-speech patterns that LLMs reuse far more than human writers do [22].
- **"Slop" is mostly verbosity, irrelevance and tone.** Annotators who rated text for slop agreed most on density and verbosity, then on relevance and tone [16].
- **Concreteness is the biggest gap.** Across 16 datasets in 9 languages, expert annotators separated human and AI text 87.6% of the time, mostly on concreteness, variation and formatting [17].
- **Performed hesitancy and tricolon.** LLM argumentative text has about twice the expert rate of hedges with no stated source ("deeply nuanced", "no easy answers") and of tricolon. Rhetorical questions that assert something go the other way: people use them about twice as often [18].
- **Lay readers go by the wrong cues.** People counted first person, contractions and family topics as human, but in the data contractions leaned AI, and grammar errors, rare word pairs and long words leaned human. These cues are easy to fake, which is why faking them proves nothing [19].
- **Human edits work and LLM edits don't.** Moderate edits by experts cut detector AUROC by up to 22%. Edits made by an LLM barely moved it [20].
- **LLM revision changes meaning.** When essays were revised by LLMs, 68.9% more of them ended up with a neutral stance. Even "fix the grammar only" edits pushed meaning in the same direction across models [21].
- **LLM revision changes register.** Rewriting personal narratives cut contractions by about 31%, first person by about 9% and function words by about 8%. Word length rose 8.5%, MTLD 53%, commas 67% and dashes 326%. Prompts to keep the voice reduced this by only about a third, and Claude sometimes added stylization in response [23]. Run `tells.py --compare` on every rewrite.
- **Vocabulary is too varied, not too plain.** Newer ChatGPT models are further from humans on lexical diversity than older ones, because they're more varied. Repeat the plain word [24].
- **Structure repeats across documents.** Models reuse the same discourse skeleton even when the content changes [25]. In fiction, AI over-explains themes and escalates flatly, and Claude's stories are among the flattest [26]. Models are so consistent that a classifier can tell which model wrote a text 97.1% of the time [27]. Writing with a model also makes different writers' content more alike [28].
- **Vocabulary keeps drifting.** After "delve" was pointed out, authors stopped using it, while other LLM-favored words kept rising [29]. People now use LLM words in unscripted speech, so a single word proves nothing [30]. Slop-pattern frequencies can run over 1000x the human rate, which is why phrase lists still catch raw output [31]. News text written by LLMs differs from human news on lexical, syntactic and morphological measures too [32].
- **Practitioner skills.** blader/humanizer has the model match a voice, audit itself in a second pass, and ask instead of inventing [33]. stop-slop keeps separate phrase, structure and example files, prefers two items to three, rules out "false agency" (things doing what people do), and scores the result out of 50, revising anything under 35 [34].

## Calibration

`tells.py` was checked against pre-2022 human prose: 41.6k words of Paul Graham essays and a set of Econlib encyclopedia entries. On the essays it finds 0.2 strong tells per 1,000 words.

| Measure | Pre-2022 human prose | Claude-assisted READMEs in this portfolio |
|---|---|---|
| Three-item "X, Y and Z" series per 1k words | 0.5 to 2.4 | 3.5 to 15.8 |
| MATTR (window 50) | 0.77 to 0.83 | 0.80 to 0.86 |
| Function words | 43 to 51% | 38 to 47% (most 40 to 43%) |
| Sentences starting And/But/So | essays 12 to 20%, reference prose 0 to 6% | about 5% in Claude rewrites [5] |

Some signals turned up in the human essays often enough to count only as weak signals. They are flagged only when there are at least three hits at more than three times the human rate. Human rates per 1k words: em dash 1.37, 2026 intensifiers 1.10, back-to-back questions 0.74, 2023-25 AI words 0.50, "rather than" 0.36, "not just X, but Y" 0.29, three sentences with the same opener 0.19, Claude idioms 0.14. Back-to-back questions and em dashes are mostly something readers *believe* is a tell. The measurements don't back that up much.

## What not to do

- Don't introduce typos, slang or "errors" to look human. Detectors and readers both catch junk, and it hurts credibility with academics [8].
- Don't run text through a chain of paraphrasers; fluency drops and Pangram-type detectors still catch most of it [8].
- Don't over-apply one fix everywhere (every paragraph ending on a short sentence, every sentence starting with "And"). A uniformly applied fix is a new tell.
- Don't claim the result is undetectable.
- Don't trust a second LLM pass to fix the first. It adds the same register drift and moves meaning toward neutral [20][21][23]. The last pass should be the writer's.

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
15. Chakrabarty et al. (2024; CHI 2025), "Can AI writing be salvaged? Mitigating idiosyncrasies and improving human-AI alignment in the writing process through edits". https://arxiv.org/abs/2409.14509
16. Shaib et al. (2025), "Measuring AI 'slop' in text". https://arxiv.org/abs/2509.19163
17. Wang et al. (2025), "Is human-like text liked by humans? Multilingual human detection and preference against AI". https://arxiv.org/abs/2502.11614
18. Bakhshi (2026), "Saying more than they know: a framework for quantifying epistemic-rhetorical miscalibration in large language models". https://arxiv.org/abs/2604.19768
19. Jakesch, Hancock & Naaman (2023), "Human heuristics for AI-generated language are flawed", PNAS 120(11). https://doi.org/10.1073/pnas.2208839120
20. Artemova et al. (2024; NAACL 2025), "Beemo: benchmark of expert-edited machine-generated outputs". https://arxiv.org/abs/2411.04032
21. Abdulhai et al. (2026), "How LLMs distort our written language". https://arxiv.org/abs/2603.18161
22. Shaib et al. (2024), "Detection and measurement of syntactic templates in generated text". https://arxiv.org/abs/2407.00211
23. van Nuenen (2026), "Voice under revision: large language models and the normalization of personal narrative". https://arxiv.org/abs/2604.22142
24. Kendro et al. (2025), "Do LLMs produce texts with 'human-like' lexical diversity?". https://arxiv.org/abs/2508.00086
25. Namuduri et al. (2025), "QUDsim: quantifying discourse similarities in LLM-generated text". https://arxiv.org/abs/2504.09373
26. Russell et al. (2026), "StoryScope: investigating idiosyncrasies in AI fiction". https://arxiv.org/abs/2604.03136
27. Sun et al. (2025), "Idiosyncrasies in large language models". https://arxiv.org/abs/2502.12150
28. Padmakumar & He (2023), "Does writing with language models reduce content diversity?". https://arxiv.org/abs/2309.05196
29. Geng & Trotta (2025), "Human-LLM coevolution: evidence from academic writing". https://arxiv.org/abs/2502.09606
30. Yakura et al. (2024), "Empirical evidence of large language model's influence on human spoken communication". https://arxiv.org/abs/2409.01754
31. Paech et al. (2025), "Antislop: a comprehensive framework for identifying and eliminating repetitive patterns in language models". https://arxiv.org/abs/2510.15061
32. Muñoz-Ortiz et al. (2023), "Contrasting linguistic patterns in human and LLM-generated news text". https://arxiv.org/abs/2308.09067
33. blader/humanizer (GitHub). https://github.com/blader/humanizer
34. hardikpandya/stop-slop (GitHub). https://github.com/hardikpandya/stop-slop
