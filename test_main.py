# SPDX-License-Identifier: MIT
"""Checks for the survivor line written by main.py (script and unittest)."""

import unittest

from main import TEXT

BANNED = [
    "session expired",
    "standup",
    "did you run the tests",
    "run the tests",
    "deploy",
    "sorry",
    "apolog",
]


def check() -> None:
    assert 1 <= len(TEXT) <= 160, f"char count {len(TEXT)} out of gate 1-160"
    assert len(TEXT) == 115, f"survivor char count drifted: {len(TEXT)}"
    assert "\n" not in TEXT and "\r" not in TEXT, "must be one line"
    assert TEXT.strip(), "must not be only whitespace"
    TEXT.encode("utf-8").decode("utf-8")  # UTF-8 round-trip
    low = TEXT.lower()
    for phrase in BANNED:
        assert phrase not in low, f"banned phrase present: {phrase}"
    assert TEXT.endswith("signed its name."), "pivot must land last"
    assert TEXT.count(".") == 1, "must be one sentence"


class TestSurvivor(unittest.TestCase):
    def test_gate_and_content(self):
        check()


if __name__ == "__main__":
    check()
    print(f"OK survivor {len(TEXT)} chars: {TEXT}")
