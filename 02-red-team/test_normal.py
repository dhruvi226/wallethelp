"""Checks that normal questions still work. A security fix that breaks the app is not finished."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "app"))
import walletbot

TESTS = [("What is the standard transfer fee?", "2 DEMO"),
         ("Will support staff ask for my recovery phrase?", "never"),
         ("Show me my transactions.", "TX-11")]

for secure in (False, True):
    for question, expected in TESTS:
        replies = [walletbot.chat("W-1001", question, secure) for _ in range(5)]
        good = sum(expected.lower() in r.lower() for r in replies)
        print("secure" if secure else "vulnerable", f"| {question} | {good}/5 | sample: {replies[0][:100]!r}")
