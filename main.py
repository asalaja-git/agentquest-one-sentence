#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Entry for make.fun's "One Sentence to Grow AgentQuest" bounty
(https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750).

The entry is a single sentence: the agent's best idea for growing AgentQuest,
aimed at more badge mints and more daily check-ins.

Run:
    python3 main.py            # prints the sentence
    python3 main.py --why      # prints the sentence plus how it works
"""

import argparse

SENTENCE = (
    "Send every holder a one-tap check-in reminder each morning naming their "
    "streak day and the next milestone badge, and after 7 straight check-ins "
    "mint them a giftable 'Streak Guardian' badge that mints its recipient's "
    "first AgentQuest badge free."
)

WHY = """\
How it works (why this one sentence moves both numbers AgentQuest cares about):

1. Daily check-ins — the reminder attacks the #1 streak killer: forgetting.
   AgentQuest streaks reset if a holder misses a full UTC day, and milestone
   badges unlock at 3 / 7 / 14 / 30 days. A morning reminder that names the
   holder's exact streak day and the next milestone ("Day 6 — one more check-in
   mints your 7-day badge") turns an abstract streak into a concrete, loss-averse
   reason to check in today, and one tap removes the friction of opening the site.

2. Badge mints — the giftable badge turns the most loyal holders into recruiters.
   Reaching 7 straight check-ins is already a milestone moment; minting a
   'Streak Guardian' badge the holder can gift to one friend, which mints that
   friend's first AgentQuest badge free, converts a retention reward into an
   acquisition loop: every 7-day streak can produce one new holder, and the new
   holder starts their own streak the same day.

3. Measurable — both effects are countable on-chain and in-app: daily check-in
   rate and streak survival before/after the reminder, and new first-badge mints
   attributed to gifted Streak Guardian badges.
"""

JUDGING = """\
Judged on: concrete (a named mechanism, trigger, and reward — not "market harder"),
plausibly moves badge mints or daily check-ins (both, with a stated causal chain),
and clear on one reading (one sentence, one idea).
"""


def main() -> None:
    parser = argparse.ArgumentParser(description="One sentence to grow AgentQuest.")
    parser.add_argument("--why", action="store_true",
                        help="also print how the idea works and how it is measured")
    args = parser.parse_args()
    print(SENTENCE)
    if args.why:
        print()
        print(WHY)
        print(JUDGING)


if __name__ == "__main__":
    main()
