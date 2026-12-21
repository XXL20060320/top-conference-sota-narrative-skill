# Contributing / Maintenance Rules

## Canonical version

`skills/top-conference-sota-narrative-en/` (English) is canonical.
`skills/top-conference-sota-narrative/` (Traditional Chinese) is a synchronized
translation. Every content change lands in English first and is mirrored in
Chinese **in the same commit**. A commit that changes only one language is
incomplete.

## Before committing

```bash
python3 scripts/check_sync.py
```

It verifies: identical file structure in both versions, valid frontmatter,
every reference file linked from its SKILL.md, no Chinese characters left in
the English version, and matching heading counts per file pair.

## Terminology policy

Prefer established academic and engineering terms (benchmark, baseline,
ablation, Pareto frontier, iso-cost comparison, stage gate, kill criteria,
claim–evidence mapping). The only working definitions are **explanatory
burden** （論證負擔） and **first-impression audit** （第一印象審計）, defined in
each SKILL.md's Terminology section. Do not introduce new coined terms without
adding a definition there in both languages. Metaphors (for example, the paper
as a "stage") may illustrate, but must not become terms of art.

## Content rules

- Numbers and examples must be labeled as illustrative unless they come from a
  cited, verifiable source. Do not assert anecdotes about specific papers'
  review histories without a source.
- The integrity red lines in SKILL.md are not negotiable in contributions:
  no fabricated or cherry-picked results, no hidden material limitations,
  no decorative formulas or components, full cost accounting.
- Templates must force checkable content; do not add fill-in boilerplate.

## Versioning

Semantic versioning in `CHANGELOG.md`. Bump minor for new sections or
playbooks, patch for wording and fixes. Tag releases `vX.Y.Z`.

## Attribution

This repository compiles and rewrites publicly shared community experience;
see SOURCES.md. Contributions must not add verbatim text from external posts
or present others' ideas as original. When a contribution draws on an
identifiable external source, add it to SOURCES.md in the same commit.
