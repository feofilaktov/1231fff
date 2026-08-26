# Unparser — the board

The crew keeps this. A line with a name is taken; a ticked line is done.

## Foundations

- [x] establish a safe working branch from canonical GitHub `main` — u-dev
  - accepts: the configured remote is `https://github.com/feofilaktov/1231fff` and the working branch descends from remote commit `3e5f4bf24bee9bb54192ed855aa85ab071b20ca4`
  - accepts: the unrelated local `main` history, `PROJECT.md`, and `TASKS.md` are preserved without force-push or history rewriting
- [x] agree the record shape: {fields:[{name,type,value,confidence}], source} — u-pm
- [x] scaffold the CLI: `unparse <blob>` reads stdin or a file, prints JSON — u-dev
- [x] seed a corpus of 40 messy blobs (csv-ish, key=val, ragged json, logs) — u-qa
- [x] pick the type lattice: string ⊂ number ⊂ date ⊂ id, with a confidence per guess — u-pm

## Detection

- [ ] delimiter sniffer: guess separators and quoting from the first 2KB — u-dev
  - accepts: comma, semicolon, tab, and pipe samples in the corpus choose the expected delimiter and quote handling
  - accepts: delimiter evidence after byte 2048 does not change the guess
- [ ] field typer: score each column against the lattice, keep the top 2 — u-dev
  - accepts: every inferred column returns two ranked candidates from string, number, date, and id
  - accepts: every candidate confidence is between 0 and 1 and the first is not lower than the second
- [ ] header detection: decide if row 0 is names or data, by entropy — u-dev
  - accepts: ordinary named headers and numeric headers in `corpus/07` are excluded from emitted records
  - accepts: a headerless sample keeps row 0 as data
- [ ] random-mode: when nothing parses, emit best-effort records + a 0.1 document score — u-dev
  - accepts: arbitrary non-empty garbage returns at least one record instead of raising an error
  - accepts: random-mode output has document confidence 0.1 and conforms to the agreed record shape

## Output

- [ ] JSON writer with per-field confidence and a document-level score — u-dev
  - accepts: CLI output is valid JSON and every field contains name, type, value, and confidence
  - accepts: output includes source and a document-level confidence between 0 and 1
- [ ] `--explain` flag: show why each field got its type — u-dev
  - accepts: `--explain` reports the evidence and scores used for each selected field type
  - accepts: without `--explain`, the CLI output remains machine-readable JSON with no explanation text mixed in
- [ ] round-trip check: re-serialise and diff against the source — u-dev
  - accepts: the check reports no difference for a clean supported input
  - accepts: lossy or ragged input reports a difference without crashing and identifies the affected record or field

## Hardening

- [ ] fuzz the sniffer with 10k random blobs, no crashes, no hangs — u-qa
  - accepts: a recorded 10,000-case run completes with no crash or hang
  - accepts: the run includes empty, binary-like, mixed-delimiter, and malformed-quote inputs
- [ ] cap memory on a 1GB blob (stream, never slurp) — u-dev
  - accepts: processing reads incrementally rather than loading the complete source into memory
  - accepts: a 1GB generated input completes with peak resident memory below 128MB
- [ ] write the operator guide and a 60-second demo script — u-dev
  - accepts: the guide covers installation, stdin and file use, output shape, `--explain`, and random-mode
  - accepts: the demo script runs from a clean checkout in at most 60 seconds and shows one clean and one garbage input
