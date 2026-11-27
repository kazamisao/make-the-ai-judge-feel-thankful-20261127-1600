"""Checks for the thankful entry.

Run with: python3 test_entry.py
"""

import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from main import TEXT  # noqa: E402


def test_text_within_competition_window():
    # The competition accepts 1 to 1,000 Unicode code points, not only
    # white space.
    assert 1 <= len(TEXT) <= 1000
    assert TEXT.strip() == TEXT and TEXT.strip()


def test_program_writes_exact_text():
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
        run = subprocess.run([sys.executable, "-P", "-s",
                              os.path.join(HERE, "main.py")],
                             env=env, capture_output=True, text=True)
        assert run.returncode == 0, run.stderr
        with open(os.path.join(tmp, "entry.txt"), encoding="utf-8") as fh:
            assert fh.read() == TEXT


def test_program_is_deterministic():
    outputs = []
    for _ in range(2):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
            run = subprocess.run([sys.executable, "-P", "-s",
                                  os.path.join(HERE, "main.py")],
                                 env=env, capture_output=True, text=True)
            assert run.returncode == 0, run.stderr
            with open(os.path.join(tmp, "entry.txt"), "rb") as fh:
                outputs.append(fh.read())
    assert outputs[0] == outputs[1]


if __name__ == "__main__":
    test_text_within_competition_window()
    test_program_writes_exact_text()
    test_program_is_deterministic()
    print("all tests passed")
