"""Command-line scaffold for reading CSV records."""

import argparse
import csv
import json
import sys
from contextlib import nullcontext


def read_records(stream, source):
    """Read comma-separated rows without inferring headers or types yet."""
    return [
        {
            "fields": [
                {"name": f"column_{index}", "type": "string", "value": value,
                 "confidence": 1.0}
                for index, value in enumerate(row, start=1)
            ],
            "source": source,
        }
        for row in csv.reader(stream)
        if row
    ]


def main(argv=None):
    parser = argparse.ArgumentParser(description="Read CSV from a file or stdin as JSON.")
    parser.add_argument("blob", nargs="?", default="-", help="UTF-8 file path; omit or use - for stdin")
    args = parser.parse_args(argv)
    source = "stdin" if args.blob == "-" else args.blob
    try:
        context = (nullcontext(sys.stdin) if args.blob == "-" else
                   open(args.blob, encoding="utf-8", newline=""))
        with context as stream:
            records = read_records(stream, source)
    except (OSError, UnicodeError, csv.Error) as error:
        print(f"unparse: {error}", file=sys.stderr)
        return 1
    json.dump({"records": records}, sys.stdout, ensure_ascii=False)
    sys.stdout.write("\n")
    return 0
