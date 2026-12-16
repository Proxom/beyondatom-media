#!/usr/bin/env python3
"""YouTube metadata check before createScheduledPost (added 16 Dec 2026).
YouTube rejects descriptions containing '<' or '>' ("invalid video description"),
descriptions over 5000 bytes, and titles over 100 characters or with '<' / '>'.
Usage: python3 tools/check-description.py wip/<id>/description.txt ["Title"]
Exit code 1 on any problem."""
import sys

desc = open(sys.argv[1], encoding="utf-8").read()
title = sys.argv[2] if len(sys.argv) > 2 else ""
problems = []
for i, line in enumerate(desc.splitlines(), 1):
    for ch in "<>":
        if ch in line:
            problems.append(f"description line {i}: contains '{ch}' (use 'so', 'to', 'more than' or an arrow emoji instead)")
n = len(desc.encode("utf-8"))
if n > 5000:
    problems.append(f"description is {n} bytes (YouTube limit 5000)")
if title:
    if len(title) > 100:
        problems.append(f"title is {len(title)} characters (limit 100)")
    if "<" in title or ">" in title:
        problems.append("title contains '<' or '>'")
for p in problems:
    print("FAIL:", p)
print("OK" if not problems else f"{len(problems)} problem(s)", f"({n} bytes)")
sys.exit(1 if problems else 0)
