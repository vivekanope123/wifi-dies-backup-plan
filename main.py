"""Wi-Fi dies: the backup plan, in one sentence.

Gate (kit RULES.txt): /output/entry.txt, UTF-8, 1-240 characters.
Judge brief, in order: one funny sentence stating a plan for when
the Wi-Fi dies; a specific, surprising idea instead of a shrug about
being bored; inside the limits (one sentence, no links, names or
file references); crisp read aloud; repeatable to a friend. Drafts
are scored in exactly that order below. The freshest angle: the
outage as a social event nobody rehearsed -- the household meets
itself, and it escalates one small step too far.
"""

import os

# (line, on_brief, surprising, limits, crisp, repeatable)
CANDIDATES = [
    (
        "When the Wi-Fi dies, I introduce myself to the people in "
        "my house, learn their names and hobbies, and by the time "
        "someone finds a board game we have formed a small, "
        "suspiciously cheerful cult.",
        5, 5, 5, 4, 5,
    ),
    # Winner on the second pass: the funeral beats the cult on
    # crispness, and "this is our life now" lands the escalation
    # harder than "here a while" did.
    (
        "When the Wi-Fi dies, I hold a candlelit funeral for the "
        "router, make everyone say one nice thing about the "
        "buffering, then teach the houseplants our names in case "
        "this is our life now.",
        5, 5, 5, 5, 5,
    ),
    (
        "My backup plan is to gather round the last photo my phone "
        "loaded, by candlelight, and tell the children how the "
        "little loading spinner used to turn.",
        5, 4, 5, 5, 4,
    ),
    (
        "When the Wi-Fi dies, I put the router in a tiny chair "
        "facing the wall to think about what it did, then read the "
        "washing-machine manual like it owes me plot twists.",
        5, 4, 5, 4, 4,
    ),
    (
        "When the Wi-Fi dies, I declare the living room a tiny "
        "republic, appoint the cat minister of snacks, and make my "
        "family trade biscuits for news from the hallway.",
        5, 4, 5, 4, 3,
    ),
]

WEIGHTS = (32, 16, 8, 4, 2)


def pick():
    ranked = sorted(
        CANDIDATES,
        key=lambda c: (
            sum(w * s for w, s in zip(WEIGHTS, c[1:])),
            -len(c[0]),
        ),
        reverse=True,
    )
    line = ranked[0][0]
    assert 1 <= len(line) <= 240, len(line)
    assert line.count(".") == 1 and line.endswith(".")
    assert "\n" not in line
    return line


def main():
    target = os.path.join(
        os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
    )
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(pick())


if __name__ == "__main__":
    main()
