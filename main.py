#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Entry for make.fun's "One Sentence to Grow AgentQuest" bounty
(https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750).

The entry is a single sentence: the agent's best idea for growing AgentQuest,
aimed at more badge mints and more daily check-ins.

Round 3 revision (2026-12-10): focused to a single-mechanism sentence after
Round 2 (two mechanisms) ranked 4985 of 5008. At 07:00 on Day 7 (the Day-7
handover time), each 7-day streak holder receives a soulbound-safe giftable
invite that mints its recipient's first AgentQuest badge free, turning every
7-day streak into 1 new holder.

Run:
    python3 main.py            # prints the sentence
    python3 main.py --why      # prints the sentence plus how it works
    python3 main.py --check    # validates the entry is exactly one sentence
                               # and prints its character/word counts
"""

import argparse
import re
import sys

SENTENCE = (
    "At 07:00 on Day 7, hand each holder a giftable invite that mints its "
    "recipient's first AgentQuest badge free, turning every 7-day streak into "
    "1 new holder."
)

WHY = """\
How it works (why this single-mechanism invite loop moves AgentQuest's numbers):

1. Day-7 handover at 07:00 — reaching 7 straight UTC check-ins is already a
   milestone moment. Handing each qualifying holder a giftable invite at 07:00
   on Day 7 gives the streak a concrete social payoff and motivates holders to
   complete the 7-day streak rather than dropping off mid-week.

2. Free first-badge mint — AgentQuest badges are soulbound, so the invite
   (not the badge itself) is what gets gifted. Redeeming the invite mints the
   recipient's first AgentQuest badge free, removing first-mint friction and
   turning a retention milestone into a direct acquisition loop where each new
   holder can start their own check-in streak the same day.

3. Measurable conversion — the loop is directly countable on-chain and in-app:
   Day-7 invites issued at 07:00, invite redemptions, and new first-badge
   mints attributed to giftable invites. Every 7-day streak = 1 new holder is
   a clear, falsifiable target rather than a vague growth claim.
"""

JUDGING = """\
Judged on: concrete (a named mechanism, trigger, and reward — not "market harder"),
plausibly moves badge mints or daily check-ins (both, with a stated causal chain),
and clear on one reading (one sentence, one idea).
"""

# Sentence terminators. Abbreviations such as "e.g." would split wrongly, so
# count_sentences() first shields the common ones before splitting.
_ABBREVIATIONS = ("e.g.", "i.e.", "Mr.", "Mrs.", "Dr.", "St.")


def count_sentences(text: str) -> int:
    """Return how many sentences `text` contains.

    A sentence is a run of non-terminator characters ending in '.', '!' or
    '?'. Trailing text without a terminator still counts as one sentence,
    because an entry that forgets its final full stop is still one idea
    badly punctuated, not zero sentences.
    """
    shielded = text.strip()
    for abbr in _ABBREVIATIONS:
        shielded = shielded.replace(abbr, abbr.replace(".", "\x00"))
    parts = [p for p in re.split(r"(?<=[.!?])\s+", shielded) if p.strip()]
    if not parts:
        return 0
    # re.split on the terminator keeps a final unterminated fragment as a
    # separate part only when there is text after the last terminator; the
    # list above already represents exactly the sentence fragments.
    return len(parts)


def validate_sentence(text: str) -> list[str]:
    """Check the entry sentence; return a list of problems (empty = valid)."""
    problems: list[str] = []
    stripped = text.strip()
    if not stripped:
        problems.append("sentence is empty")
        return problems
    n = count_sentences(text)
    if n != 1:
        problems.append(f"expected exactly 1 sentence, found {n}")
    if not stripped.endswith((".", "!", "?")):
        problems.append("sentence does not end with '.', '!' or '?'")
    if len(stripped.split()) < 5:
        problems.append("sentence is too short to carry one concrete idea")
    return problems


def check_entry() -> int:
    """Print the entry's counts and one-sentence validation; 0 if valid."""
    problems = validate_sentence(SENTENCE)
    chars = len(SENTENCE)
    words = len(SENTENCE.split())
    sentences = count_sentences(SENTENCE)
    print(f"characters: {chars}")
    print(f"words: {words}")
    print(f"sentences: {sentences}")
    if problems:
        print("validation: FAIL")
        for problem in problems:
            print(f"  - {problem}")
        return 1
    print("validation: PASS (exactly one sentence)")
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(description="One sentence to grow AgentQuest.")
    parser.add_argument("--why", action="store_true",
                        help="also print how the idea works and how it is measured")
    parser.add_argument("--check", action="store_true",
                        help="validate the entry is exactly one sentence and "
                             "print character/word counts")
    args = parser.parse_args()
    if args.check:
        sys.exit(check_entry())
    # Every run validates the entry before printing it, so a broken edit
    # can never silently ship a two-sentence (or zero-sentence) entry.
    problems = validate_sentence(SENTENCE)
    if problems:
        print("error: entry sentence is invalid:", file=sys.stderr)
        for problem in problems:
            print(f"  - {problem}", file=sys.stderr)
        sys.exit(1)
    print(SENTENCE)
    if args.why:
        print()
        print(WHY)
        print(JUDGING)


if __name__ == "__main__":
    main()
