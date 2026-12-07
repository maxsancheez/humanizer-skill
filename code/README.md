# tells.py

A standard-library Python script that runs the mechanical part of the humanizer skill's diagnosis. It finds phrase-level tells and quotes each one, then prints rhythm and punctuation metrics. It doesn't rewrite anything.

## Run it

```bash
python3 tells.py samples/ai_draft.txt samples/humanized.txt
```

Use `-q` to print only the summary and metrics, or pipe text in:

```bash
pbpaste | python3 tells.py -
```

To check a rewrite against its source, pass both files:

```bash
python3 tells.py --compare original.md rewrite.md
```

That prints the normal report for the rewrite and then `DRIFT` lines for any way it got more polished than the original: words got longer or vocabulary more varied, function words or contractions or "I" went down, or commas, dashes and three-item lists went up. LLM rewrites drift in exactly those directions (van Nuenen 2026).

The exit code is `0` when nothing is flagged and `1` otherwise, so it works as a pre-publish check in a script or git hook. Code blocks, tables, link URLs and a trailing `## Sources` section are skipped before anything is measured.

## What it reports

Each hit is labeled rhetorical, framing, vocabulary, punctuation or structure. Below the hits comes a metrics line: sentence count, mean sentence length, the coefficient of variation of sentence length (under about 0.45 reads machine-made), the share of sentences that start with And, But or So, and colons, bold phrases, parentheses and semicolons per 1,000 words. A register line follows: word length, MATTR (vocabulary variety over a 50-word window), share of function words, and contractions, first person, commas, dashes and "X, Y and Z" series per 1,000 words. `WARN` lines appear when a metric falls outside the human range.

The ranges come from the 2026 studies and from a calibration run on pre-2022 human prose (41.6k words of Paul Graham essays plus Econlib encyclopedia entries). Human essays there have 0.5 to 2.4 three-item series per 1,000 words, MATTR 0.77 to 0.83 and 43 to 51% function words. Labels that also showed up in those essays, such as em dashes, back-to-back questions, "rather than" and 2023-25 AI words, are marked `(weak)`. A weak label adds to the tell count only when it has three or more hits at over three times the human rate, and then it is marked `(weak, dense)`.

## Files

`tells.py` is the detector; the patterns live in the `PATTERNS` list near the top, and you can add your own there. `samples/ai_draft.txt` is a deliberately tell-heavy paragraph written for the demo, and `samples/humanized.txt` is the same content rewritten by hand.

## Limits

Regexes are blunt. "Studies show" is flagged as unnamed authority even when a citation follows it, and a word quoted as an example gets flagged like any other. The script counts tells; it doesn't detect AI, since a person can write "pivotal" and a model can write clean prose. The three-item count is approximate: it matches "clause, phrase and word" as well as real lists, and it counts factual enumerations (three authors, three file types) the same as rhetorical ones, so read the matches before cutting anything. The sentence splitter is naive, so the sentence-level checks miss some cases and occasionally count across a heading.
