# tells.py

A standard-library Python script that runs the mechanical part of the humanizer skill's diagnosis. It finds phrase-level tells, quotes each one, and prints rhythm and punctuation metrics. It doesn't rewrite anything.

## Run it

```bash
python3 tells.py samples/ai_draft.txt samples/humanized.txt
```

Use `-q` to print only the summary and metrics, or pipe text in:

```bash
pbpaste | python3 tells.py -
```

The exit code is `0` when nothing is flagged and `1` otherwise, so it works as a pre-publish check in a script or git hook. Code blocks, tables, link URLs and a trailing `## Sources` section are skipped before anything is measured.

## What it reports

Each hit is labeled rhetorical, framing, vocabulary, punctuation or structure. Below the hits comes a metrics line: sentence count, mean sentence length, the coefficient of variation of sentence length (under about 0.45 reads machine-made), the share of sentences that start with And, But or So, and colons, bold phrases, parentheses and semicolons per 1,000 words. `WARN` lines appear when a metric falls outside the range the 2026 studies report for human writing.

## Files

`tells.py` is the detector; the patterns live in the `PATTERNS` list near the top, and you can add your own there. `samples/ai_draft.txt` is a deliberately tell-heavy paragraph written for the demo, and `samples/humanized.txt` is the same content rewritten by hand.

## Limits

Regexes are blunt. "Studies show" is flagged as unnamed authority even when a citation follows it, and a word quoted as an example gets flagged like any other. The script counts tells; it doesn't detect AI, since a person can write "pivotal" and a model can write clean prose. The sentence splitter is naive, so the sentence-level checks miss some cases and occasionally count across a heading.
