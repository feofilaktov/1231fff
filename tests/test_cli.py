import json
import subprocess
import sys

import tempfile
import unittest
from pathlib import Path


def run_cli(*args, input=None):
    return subprocess.run([sys.executable, "-m", "unparse", *args], input=input,
                          text=True, capture_output=True)


def check_file_and_stdin(tmp_path, stdin_args):
    blob = 'Alice,42\n"Боб, Jr",7\n'
    path = tmp_path / "input.csv"
    path.write_text(blob, encoding="utf-8")
    stdin_result = run_cli(*stdin_args, input=blob)
    file_result = run_cli(str(path))
    assert stdin_result.returncode == file_result.returncode == 0
    assert stdin_result.stderr == file_result.stderr == ""
    stdin_records = json.loads(stdin_result.stdout)["records"]
    file_records = json.loads(file_result.stdout)["records"]
    assert [r["source"] for r in stdin_records] == ["stdin", "stdin"]
    assert [r["source"] for r in file_records] == [str(path), str(path)]
    assert [r["fields"] for r in stdin_records] == [r["fields"] for r in file_records]
    assert [[f["value"] for f in r["fields"]] for r in stdin_records] == [
        ["Alice", "42"], ["Боб, Jr", "7"]]
    assert stdin_records[0]["fields"][0] == {
        "name": "column_1", "type": "string", "value": "Alice", "confidence": 1.0}


def check_empty_input():
    result = run_cli(input="")
    assert result.returncode == 0
    assert json.loads(result.stdout) == {"records": []}


def check_missing_file(tmp_path):
    result = run_cli(str(tmp_path / "missing.csv"))
    assert result.returncode == 1
    assert result.stdout == ""
    assert "unparse:" in result.stderr


def check_invalid_utf8_file(tmp_path):
    path = tmp_path / "binary.csv"
    path.write_bytes(b"\xff")
    result = run_cli(str(path))
    assert result.returncode == 1
    assert result.stdout == ""
    assert "unparse:" in result.stderr


class CliTests(unittest.TestCase):
    def test_stdin_and_file(self):
        for args in [(), ("-",)]:
            with self.subTest(args=args), tempfile.TemporaryDirectory() as directory:
                check_file_and_stdin(Path(directory), args)

    def test_empty(self):
        check_empty_input()

    def test_missing(self):
        with tempfile.TemporaryDirectory() as directory:
            check_missing_file(Path(directory))

    def test_encoding(self):
        with tempfile.TemporaryDirectory() as directory:
            check_invalid_utf8_file(Path(directory))
