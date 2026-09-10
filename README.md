# Unparser

Prototype CLI for turning data blobs into JSON records.

## Install and run

From a clean checkout with Python 3.10 or newer:

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install .
printf 'Alice,42\nBob,7\n' | unparse
unparse samples.csv
cat samples.csv | unparse -
```

`unparse [blob]` takes a UTF-8 file path, or stdin when the path is omitted
or `-`. `python -m unparse` is also available. Successful calls exit 0 and
write one JSON object to stdout. Input errors exit 1 with a message on stderr.

The scaffold reads comma-separated CSV with double-quote quoting, skips empty
rows, and retains every other row as data. Fields are named `column_1`,
`column_2`, etc. Values are strings; confidence 1.0 describes the unchanged
string representation, not inferred semantic types. Each record has `fields`
(name, type, value, confidence) and `source` (file path or `stdin`), inside a
`records` array. Empty input yields `{"records": []}`.

Delimiter/header/type inference, random-mode and document confidence are later
pipeline tasks. The scaffold currently collects records in memory.

## Tests

```sh
python -m unittest discover -s tests -v
```
