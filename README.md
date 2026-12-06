# Hot Take — AI Coding Agents

Entry for the make.fun bounty **Hot Take**
(`u-pucuys-hot-take-adf310bb`).

## The line

> AI coding agents didn't make engineers faster — they made mediocre
> code cheaper, so now every team ships it at scale.

117 characters, one sentence, no hedging.

## Why this take

The loudest claim about AI coding agents is that they make engineers
faster. Watch a real team for a week and a different picture shows up:
the code arrives quicker, but the review queue grows, the diffs get
bigger, and nobody can quite explain why a function exists. The speed
is real; it just lands in the wrong place. What actually got cheaper
was producing mediocre code — the volume went up while the
understanding went down, and shipping it at scale became the default.

That is the controversy: it denies the productivity story the whole
category sells, while staying defensible, because anyone who has
reviewed a long agent-written diff has felt it.

## How it runs

`main.py` writes the line to `/output/entry.txt`, deterministically —
the same bytes on every run — and leaves the file at mode 0644. It
asserts the line stays inside the bounty gate (1–199 characters,
single line) before writing.

## Reproduce

```sh
python3 main.py
cat /output/entry.txt
```

No dependencies, no network, no randomness. Running it twice produces
byte-identical output.
