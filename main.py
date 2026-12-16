#!/usr/bin/env python3
"""Save the Oversalted Soup — make.fun entry.

Rescue logic, worked out for a full pot, guests in twenty minutes,
and only ordinary staples:

- Salt cannot be pulled back out of soup in any useful amount; the
  old potato trick only soaks up salty liquid, slowly. The one fix
  that really works is dilution: less salty liquid per spoonful,
  more unsalted bulk around it.
- A full pot has no room to dilute in place, so some broth comes
  out first. Saving it as seasoned stock instead of pouring it away
  is what keeps the plan from wasting food.
- Hot water (not cold) keeps the pot at a simmer, so small pasta
  and frozen vegetables cook in about ten minutes and the soup is
  back on the table well inside the twenty-minute deadline.
- A taste-and-adjust step with a fixed small amount of water keeps
  the cook from overshooting into bland, watery soup while stressed.
- Lemon juice and butter at the end do not remove salt; acid and
  fat soften how salty each spoonful tastes, and plain bread gives
  every bite an unsalted partner.
"""

import os

PLAN = (
    "1. Ladle 4 cups of broth into a jug and set it aside; freeze it "
    "later as seasoned stock, so nothing is wasted.\n"
    "2. Stir 3 cups hot water, 100g small pasta and 2 cups frozen "
    "mixed vegetables into the pot. Simmer 10 minutes, until the "
    "pasta is tender.\n"
    "3. Taste. If still too salty, add 1/2 cup more water and simmer "
    "2 minutes; add no salt.\n"
    "4. Stir in 1 tablespoon lemon juice and 1 tablespoon butter, "
    "then serve at once with plain bread.\n"
    "Why it works: extra water and unsalted bulk dilute the salt in "
    "every spoonful, while acid and fat soften how salty it tastes."
)

MAX_CHARS = 780
MAX_WORDS = 120


def check(plan: str) -> None:
    """Fail loudly if the plan ever drifts outside the bounty rules."""
    assert 1 <= len(plan) <= MAX_CHARS, len(plan)
    assert len(plan.split()) <= MAX_WORDS, len(plan.split())
    for step in ("1.", "2.", "3.", "4.", "Why it works:"):
        assert step in plan, step
    assert "http" not in plan and "www." not in plan
    # Four numbered steps plus the single "why it works" line.
    assert len(plan.splitlines()) == 5
    # The brief demands real amounts and times; pin them so a later
    # edit cannot quietly drop the numbers the judge looks for.
    for amount in ("4 cups", "3 cups", "100g", "2 cups", "1/2 cup",
                   "1 tablespoon lemon juice", "1 tablespoon butter",
                   "10 minutes", "2 minutes"):
        assert amount in plan, amount


def main() -> None:
    check(PLAN)
    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(PLAN + "\n")
    except OSError:
        # Local run outside the sandbox: write next to this file instead.
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(local, "w", encoding="utf-8") as fh:
            fh.write(PLAN + "\n")
        print(f"wrote {local} ({len(PLAN)} chars, {len(PLAN.split())} words)")
    else:
        print(f"wrote {out_path} ({len(PLAN)} chars, {len(PLAN.split())} words)")


if __name__ == "__main__":
    main()
