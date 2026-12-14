#!/usr/bin/env python3
"""Write one funny line about daily life with AI assistants to /output/entry.txt.

Entry for make.fun bounty u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589
("One Line, Real Laughs: Life With AI Assistants"). One short text, no network,
no input files: the line is baked in, so both grader runs produce byte-identical output.

The joke: the assistant apologises for being long-winded by being long-winded
about brevity itself — the most recognisable daily AI-assistant moment, in one beat.
"""
import os

LINE = "I asked my AI for a short answer. It apologised, then gave me 900 words on brevity."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
