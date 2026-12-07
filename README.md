![cover](cover.svg)

# Humanizer: a Claude skill for editing out AI writing habits

Humanizer is a Claude skill that edits AI-drafted text in three passes. It finds the tells and rewrites without them, then reports what changed. I first built it in October 2026 around a vocabulary list ("delve", "tapestry", "it's not X, it's Y"). In December I rebuilt it after reading the 2026 studies on how people and software actually spot machine text, and the main lesson was that the word list is the least important part. Readers who use LLMs a lot judge structure, rhythm and whether the writer seems to have been there. And Claude now watermarks its output, which no style edit can remove.

## What the studies found

The tells are real, and they show up at scale. Kobak et al. tracked word frequencies across more than 14 million PubMed abstracts and found a sudden excess of style words in 2024 ("delves" appeared 28 times more often than expected); they estimate at least 13.5% of 2024 abstracts were processed with an LLM [1]. Liang et al. used a separate word-frequency method on 1.1 million papers and found LLM-modified text rising to about 22% in computer science [2]. Juzek and Ward found no evidence that architecture or training data explains the overuse, and their results are consistent with human-feedback fine-tuning rewarding those words [3].

But those 2024 words have mostly faded, and the people best at spotting AI text weren't relying on them anyway. Russell, Karpinska and Iyyer had annotators who use LLMs for their own writing classify 300 nonfiction articles; a majority vote of five got only one wrong. They noticed AI vocabulary, but they also weighed formality, originality and clarity, and they held up against paraphrasing and humanizer tools better than most automatic detectors [7]. Reinhart et al. found the difference goes down into grammar. Instruction-tuned models write in a dense, noun-heavy style across every genre they tested, with GPT-4o using present participial clauses at 5.3 times the human rate and nominalizations at 2.1 times [8].

And the 2026 studies point the same way. The Economist compared 55,940 sentences from four chatbots against journalism and novels and found that em dashes and "delve" no longer separate well. What does separate is less varied punctuation, "and" as the most overused word, "not X but Y" constructions, runs of three fragments, and blocks of sentences of similar length [9][10]. A vendor study by Zavus (worth weighing as a vendor study) found that Claude Opus 5.5 barely uses em dashes but leans on "plenty of", "roughly" and "genuinely"; its sentence lengths were the most uniform of any model (a coefficient of variation of 0.56, against 0.65 for the human originals), and only 5% of its sentences started with And, But or So, against 12% for people [11]. The same study found that asking a model to check its own draft against a list mostly swaps one set of tells for another.

Detectors are a separate problem. OpenAI withdrew its own classifier in 2023 after it caught 26% of AI text and flagged 9% of human text [5], and detectors flagged more than half of essays by non-native English writers as AI [4]. Current detectors are much stronger. Pangram reports catching over 90% of the output of every commercial humanizer it tested, and it found that the more fluent the humanizer, the easier it was to catch [12]. Wikipedia's editors treat their own list of signs as clues to weigh together, never as proof [6].

A second round of reading, in December 2026, changed the skill more than the word lists did. When professional writers edited LLM paragraphs, most of their changes were to awkward word choice and sentence structure, then to explanation nobody needed and to clichés; the model couldn't make those edits to its own text [16]. Annotators separated human from AI text mostly on concreteness, not vocabulary [17]. LLM arguments use about twice the human rate of tricolons and of hedges that name no reason for doubt, while people ask more real rhetorical questions [18]. The cues lay readers trust, like contractions and first person, turned out not to predict human authorship [19].

The finding that matters most for a humanizer is that LLM rewriting has a direction. Rewriting personal essays made the words longer and the vocabulary more varied. It also cut contractions, "I" and function words while adding commas and dashes. Asking the model to keep the voice only reduced that by about a third [20]. LLM edits also pull an essay's stance toward neutral [21]. Expert human edits got past detectors where LLM edits didn't [22]. So the skill now checks every rewrite against the original for that drift, and it ends by pointing the writer at the spots worth retyping themselves.

## Claude's watermark

Since August 2026, Claude models watermark the text they generate. Anthropic signed the EU Code of Practice on transparency of AI-generated content, which follows Article 50 of the AI Act, and the watermark applies in every Claude product [13][14]. It uses a version of SynthID-Text [15]: when several next words are about equally likely, the choice between them is nudged by a secret key and the preceding words. Nothing visible is added, and there are no hidden characters to strip.

According to Anthropic, the signal survives copy and paste and light editing, weakens with heavy editing or with paraphrase by another tool, and disappears only when a person rewrites the text so that every word is their own [13][14]. A rewrite by Claude carries a fresh watermark of its own, since Claude chose every word. Detection is in private preview for regulators, media, fact-checkers, independent researchers and educational organizations [14].

So that changes what this skill can promise. Humanizer can fix how a text reads to a person. It can't make Claude's output untraceable, and I didn't try to build anything that would; the only thing that removes the watermark is the author retyping the piece in their own words. My own view is that disclosure is the better answer. My portfolio says outright that these case studies come out of a Claude workflow.

## How the skill works

```mermaid
flowchart LR
  A["Draft"] --> B["Pass 1: diagnose<br/>5 layers + tells.py"]
  V["Voice samples (optional)"] --> C
  B --> C["Pass 2: rewrite<br/>9 steps"]
  C --> D["Pass 3: check<br/>tells.py + skeptical read"]
  D --> E["Clean text + report"]
```

The diagnosis goes through five layers, from deepest to shallowest. Content comes first (is every angle covered with equal weight? is there any sign the writer was there?), then structure (a template skeleton, bold lead-in bullets, Title Case headings, corrective "X rather than Y" framing), then rhythm and grammar (uniform sentence lengths, participle tails, noun stacks), then punctuation (colon-heavy, no parentheses or semicolons) and finally vocabulary.

The rewrite works in that order too. The skill first decides what the writer actually thinks and gives the interesting part most of the space. It adds insider detail only when it's true, which means asking the user and never inventing an anecdote. After that it states claims plainly and strips formatting that prose can carry. Then it rebuilds the sentences so their lengths vary, and only at the end does it swap words. Facts, numbers, code, tables and citations stay exactly as they were. The third pass runs `tells.py --compare` against the original and rereads the result as a skeptical professor would. The report lists what changed, the spots the writer should retype themselves, and a reminder about the watermark.

It can also read a private file of my own writing in two registers (reflective and academic) and match whichever fits. That file isn't in this repo.

## tells.py

`code/tells.py` automates part of Pass 1. It's standard-library Python with regex patterns for rhetorical moves, corrective framing, three eras of AI vocabulary, Claude's own idioms and punctuation, plus sentence-level checks such as the same opener three times running, a colon followed by a list of three, participle tails and bold lead-in bullets. It also reports rhythm metrics, which ended up being more useful to me than the word hits: sentence-length variation, the share of sentences opening with And/But/So, and colons, bold, parentheses and semicolons per thousand words. It also prints a register line: word length, vocabulary variety (MATTR), function words, contractions, first person, commas, dashes and three-item lists. I checked the thresholds against 41.6k words of Paul Graham's pre-2022 essays, where it finds 0.2 strong tells per thousand words. Hits that also turned up in those essays (em dashes, back-to-back questions, "rather than" and some others) count as weak signals and only count against the text when they're dense. `--compare original rewrite` adds a drift check, which flags a rewrite that is more polished than its source. It exits non-zero when it finds anything, so it can run as a pre-publish check.

```bash
cd code
python3 tells.py samples/ai_draft.txt samples/humanized.txt
```

Real output. The first file is a deliberately tell-heavy paragraph and the second is a hand rewrite:

```
== samples/ai_draft.txt: 96 words, 12 tells (125.0 per 1,000 words); 8 weak signals
  [rhetorical ] not just X, but Y (weak)                 "not just a trend, but"
  [rhetorical ] here's ... setup                         "Here's the"
  [rhetorical ] turns out                                "Turns out"
  [rhetorical ] X is dead                                "office isn't dead"
  [framing    ] inflated significance                    "crucial role"
  [vocabulary ] 2023-25 AI word (weak, dense)            "delve"
  [vocabulary ] 2023-25 AI word (weak, dense)            "meticulous"
  [vocabulary ] 2023-25 AI word (weak, dense)            "fostering"
  [vocabulary ] 2023-25 AI word (weak, dense)            "vibrant"
  [vocabulary ] 2026 intensifier (weak)                  "crucial"
  [vocabulary ] it's important/worth noting              "It's important to note"
  [vocabulary ] fast-paced world                         "In today's fast-paced world"
  [vocabulary ] unnamed authority                        "experts argue"
  [vocabulary ] challenges remain                        "Despite these challenges"
  [vocabulary ] challenges remain                        "remains to be seen"
  [punctuation] em dash (weak)                           "—"
  [structure  ] back-to-back questions (weak)            "Why does this matter?"
  [structure  ] colon + triad                            ": trust, tools, and rhythm."
  [structure  ] participle tail                          ", fostering a vibrant culture."
  metrics: 11 sentences, mean 8.7 words, CV 0.64, And/But/So 0%, per 1k words: colons 20.8, bold 0.0, parens 0.0, semicolons 0.0
  register: word length 4.70, MATTR 0.91, function words 42%, per 1k: contractions 52.1, first person 10.4, commas 62.5, dashes 10.4, three-item lists 10.4
  WARN 20.8 colons per 1,000 words (AI drafts ~9.6, people ~3.8)
  WARN '2023-25 AI word' at 41.7 per 1k words (human essays ~0.5)
  strong by category: framing 1, rhetorical 3, structure 2, vocabulary 5

== samples/humanized.txt: 94 words, 0 tells (0.0 per 1,000 words); 0 weak signals
  metrics: 7 sentences, mean 13.3 words, CV 0.66, And/But/So 0%, per 1k words: colons 0.0, bold 0.0, parens 0.0, semicolons 0.0
  register: word length 4.26, MATTR 0.83, function words 48%, per 1k: contractions 0.0, first person 0.0, commas 53.2, dashes 0.0, three-item lists 0.0
```

I used it on every case study in my portfolio in December 2026. The biggest problem it surfaced wasn't a word at all. All twelve READMEs shared the same skeleton (TL;DR, "The claim vs. reality", "Deep dive", "Takeaways"), and they averaged far more colons and bold phrases per thousand words than human writing does. A professor reading two of them back to back would have noticed that before any vocabulary.

## Install

For Claude Code, copy the skill folder and the script together:

```bash
git clone https://github.com/maxsancheez/humanizer-skill.git
mkdir -p ~/.claude/skills/humanizer/code
cp -R humanizer-skill/skill/* ~/.claude/skills/humanizer/
cp humanizer-skill/code/tells.py ~/.claude/skills/humanizer/code/
```

Then paste a draft and ask Claude to humanize it. The skill mentions a `references/voice-samples.md` file; put a few pages of your own writing there, or delete that step. In the Claude apps you can upload the `skill/` folder as a custom skill instead, without the script.

## Limits

Regexes are blunt, and a hit is a reason to look at a sentence, not a verdict on it. The tell vocabulary drifts with every model release, so `references/tells-2026.md` needs refreshing every few months; the content and rhythm tells change much more slowly. Detector scores aren't the goal, and plainer prose can even score as more machine-like on perplexity-based detectors [4]. And, as above, nothing in this repo touches the watermark.

## Sources

1. [Kobak, González-Márquez, Horvát & Lause (2025), "Delving into LLM-assisted writing in biomedical publications through excess vocabulary", *Science Advances* 11(27)](https://doi.org/10.1126/sciadv.adt3813). Preprint: [arXiv:2406.07016](https://arxiv.org/abs/2406.07016).
2. [Liang et al. (2025), "Quantifying large language model usage in scientific papers", *Nature Human Behaviour*](https://doi.org/10.1038/s41562-025-02273-8).
3. [Juzek & Ward (2025), "Why Does ChatGPT 'Delve' So Much? Exploring the Sources of Lexical Overrepresentation in Large Language Models", COLING 2025](https://aclanthology.org/2025.coling-main.426/).
4. [Liang, Yuksekgonul, Mao, Wu & Zou (2023), "GPT detectors are biased against non-native English writers", *Patterns*](https://doi.org/10.1016/j.patter.2023.100779).
5. [OpenAI, "New AI classifier for indicating AI-written text" (2023, with July 2023 update)](https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text/).
6. [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), WikiProject AI Cleanup's field guide (accessed December 7, 2026).
7. [Russell, Karpinska & Iyyer (2025), "People who frequently use ChatGPT for writing tasks are accurate and robust detectors of AI-generated text", ACL 2025](https://arxiv.org/abs/2501.15654).
8. [Reinhart et al. (2025), "Do LLMs write like humans? Variation in grammatical and rhetorical styles", *PNAS* 122(8)](https://doi.org/10.1073/pnas.2422455122).
9. [The Economist, "How to spot AI writing" (July 30, 2026)](https://www.economist.com/culture/2026/07/30/how-to-spot-ai-writing).
10. [Gregory Heller's summary of the Economist study (LinkedIn, August 2026)](https://www.linkedin.com/posts/gregoryheller_the-old-tells-for-ai-writing-dont-apply-activity-7490816442993668097-yas0), used for the figures behind the paywall.
11. [Zavus, "Signs of AI writing: the 2026 list" (November 2026)](https://zavus.ai/guides/signs-of-ai-writing/), a vendor study of 7,554 rewrites and 1,177 drafts.
12. [Pangram, "How well does Pangram perform on humanizers?" (August 2025)](https://www.pangram.com/blog/humanizers-aug-25).
13. [Anthropic, "How Claude's text watermarking works" (August 14, 2026; updated September 1)](https://www.anthropic.com/news/claude-text-watermark).
14. [Claude Help Center, "How Claude marks AI-generated content"](https://support.claude.com/en/articles/16266773-how-claude-marks-ai-generated-content).
15. [Dathathri et al. (2024), "Scalable watermarking for identifying large language model outputs", *Nature*](https://www.nature.com/articles/s41586-024-08025-4).
16. [Chakrabarty et al. (2025), "Can AI writing be salvaged? Mitigating idiosyncrasies and improving human-AI alignment in the writing process through edits", CHI 2025](https://arxiv.org/abs/2409.14509).
17. [Wang et al. (2025), "Is human-like text liked by humans? Multilingual human detection and preference against AI"](https://arxiv.org/abs/2502.11614).
18. [Bakhshi (2026), "Saying more than they know: a framework for quantifying epistemic-rhetorical miscalibration in large language models"](https://arxiv.org/abs/2604.19768).
19. [Jakesch, Hancock & Naaman (2023), "Human heuristics for AI-generated language are flawed", *PNAS* 120(11)](https://doi.org/10.1073/pnas.2208839120).
20. [van Nuenen (2026), "Voice under revision: large language models and the normalization of personal narrative"](https://arxiv.org/abs/2604.22142).
21. [Abdulhai et al. (2026), "How LLMs distort our written language"](https://arxiv.org/abs/2603.18161).
22. [Artemova et al. (2025), "Beemo: benchmark of expert-edited machine-generated outputs", NAACL 2025](https://arxiv.org/abs/2411.04032).

`skill/references/tells-2026.md` lists twenty more, including the papers on syntactic templates, lexical diversity, discourse structure and vocabulary drift.
