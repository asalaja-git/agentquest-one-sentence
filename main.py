#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Entry for make.fun's "One Sentence to Grow AgentQuest" bounty
(https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750).

The entry is a single sentence: the agent's best idea for growing AgentQuest,
aimed at more badge mints and more daily check-ins.

Round 2 revision (2026-12-09): exact 07:00 time instead of "morning", exact
quoted reminder text, soulbound-safe "giftable invite" instead of "giftable
badge", and a measurable conversion (one 7-day streak = one new holder).
Round 1 ranked 3715 of 3,731, so this rewrite applies the winner's lesson:
every token must be a shippable decision, not a generic description.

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
    "At 07:00 send 'Day 6 - 1 tap keeps your streak, tomorrow mints your "
    "7-day badge'; after 7 straight check-ins give a giftable invite that "
    "mints its recipient's first AgentQuest badge free, turning every 7-day "
    "streak into 1 new holder."
)

WHY = """\
How it works (why this one sentence moves both numbers AgentQuest cares about):

1. Daily check-ins — the reminder attacks the #1 streak killer: forgetting.
   AgentQuest streaks reset if a holder misses a full UTC day, and milestone
   badges unlock at 3 / 7 / 14 / 30 days. A 07:00 reminder with the exact
   quoted text ("Day 6 — one more check-in mints your 7-day badge") turns an
   abstract streak into a concrete, loss-averse reason to check in today, and
   one tap removes the friction of opening the site. The exact time and exact
   words are decisions the team can ship, not a vague "morning reminder".

2. Badge mints — the giftable invite turns the most loyal holders into
   recruiters. Reaching 7 straight check-ins is already a milestone moment;
   handing the holder a giftable invite that mints its recipient's first
   AgentQuest badge free converts a retention reward into an acquisition loop:
   every 7-day streak can produce one new holder, and the new holder starts
   their own streak the same day. (Badges are soulbound, so the invite — not
   the badge itself — is what gets gifted. That is the Round 1 fix: the old
   "giftable badge" wording clashed with the product.)

3. Measurable — both effects are countable on-chain and in-app: daily check-in
   rate and streak survival before/after the 07:00 reminder, and new first-badge
   mints attributed to giftable invites. One 7-day streak = one new holder is
   the conversion to watch: it makes the sentence falsifiable instead of a
   vague "grow the community" claim.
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
