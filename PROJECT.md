# unparser — project profile

## Where things are

- git: local
- branch: main
- connection: (the github/gitlab connection that reaches that remote, if any)
- deploy: prototype — a single CLI binary; the demo runs from the terminal

## Environments

- prod: url=https://unparser.example reach=web
- local: host=localhost

## Documentation

# Unparser

A prototype that ingests **arbitrary, messy or random** data blobs — ragged CSV, `key=value` dumps, half-broken JSON, log lines — and reverse-engineers them into clean typed records, with a **confidence score per field**.

## Why
Real pipelines break on inputs nobody specified. Unparser assumes the worst: no schema, no header guarantees, mixed delimiters. It guesses, scores its own guess, and never crashes on garbage.

## How it works
1. **Sniff** — detect delimiter, quoting and whether row 0 is a header.
2. **Type** — score each column against the lattice `string ⊂ number ⊂ date ⊂ id`.
3. **Emit** — JSON records, each field tagged with a type and a 0–1 confidence, plus a document-level score.
4. **Random-mode** — when nothing parses cleanly, produce best-effort records with a low score rather than failing.

## Layout
- `unparse/` — the CLI and the pipeline
- `corpus/` — 40 messy sample blobs used in tests
- `tests/` — round-trip and fuzz tests

> Prototype. Not production. The point is to show the shape, not to ship it.
- Canonical repository: https://github.com/feofilaktov/1231fff, default branch main. GitHub write access was verified by commit 3e5f4bf24bee9bb54192ed855aa85ab071b20ca4. The pre-existing local main at b07d0ea has unrelated history and must not be pushed over remote main.
