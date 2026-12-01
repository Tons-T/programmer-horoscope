#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope.

make.fun entry: writes one horoscope line (1-159 chars) to /output/entry.txt.
"""
import os

# The punchline: a horoscope forecast where Mercury retrograde hits the
# deploy pipeline, so Friday's fixed bug comes back Monday in disguise.
LINE = "Mercury enters your deploy pipeline: the bug you fixed Friday returns Monday wearing a different stack trace."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

print(LINE)
