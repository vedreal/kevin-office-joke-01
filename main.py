"""The Funniest Office Joke, Judged Head to Head.

One short line about office life is the whole entry. The judge reads
entries two at a time against its published brief, most important first:

  1. A real one-line joke about office life, with a setup and a turn.
  2. Turns on something anyone who has worked in an office knows:
     the meeting that could have been an email, the reply-all, the
     printer that jams on the deadline.
  3. Surprises, with a turn the reader does not see coming, rather
     than stating a complaint plainly.
  4. Lands in one line, every word earning its place, punchline last.
  5. Feels new rather than like a joke already going round the office.

This program scores ten fresh candidates against that brief, in order,
and writes the winner to /output/entry.txt (the gate wants 1-200
characters of UTF-8 text, not only white space).
"""

# Criterion weights, in the judge's own order (setup+turn first, freshness
# last). Each candidate is scored 0-2 per criterion, so the ceiling is
# (5 + 4 + 3 + 2 + 1) * 2 = 30 points.
WEIGHTS = {
    "setup_turn": 5,   # real joke: a setup that turns
    "universal": 4,    # office life anyone recognises
    "surprise": 3,     # a turn the reader does not see coming
    "tight": 2,        # every word earns its place, punchline last
    "fresh": 1,        # feels new, not a joke going round the office
}

# (line, {criterion: 0-2}) — scored honestly against the brief.
CANDIDATES = [
    (
        "I asked the printer for one copy of my resignation. "
        "It jammed, printed 400, and HR thinks I'm starting a union.",
        {"setup_turn": 2, "universal": 2, "surprise": 2, "tight": 2, "fresh": 2},
    ),
    (
        "Our team building exercise was trust falls. I fell, nobody "
        "caught me, and somehow that was still the most productive "
        "meeting this quarter.",
        {"setup_turn": 2, "universal": 1, "surprise": 1, "tight": 1, "fresh": 1},
    ),
    (
        "I put 'per my last email' in a message to my own reflection. "
        "It apologised.",
        {"setup_turn": 2, "universal": 2, "surprise": 2, "tight": 1, "fresh": 2},
    ),
    (
        "The office plants died of neglect, so Facilities replaced them "
        "with a poster of plants. Morale has never been higher.",
        {"setup_turn": 2, "universal": 1, "surprise": 2, "tight": 2, "fresh": 2},
    ),
    (
        "My calendar invited me to a meeting about meetings. I declined, "
        "and was invited to a meeting about why I declined.",
        {"setup_turn": 2, "universal": 2, "surprise": 1, "tight": 2, "fresh": 1},
    ),
    (
        "The Wi-Fi went down for ten minutes. We discovered the office "
        "has windows, a view, and feelings.",
        {"setup_turn": 2, "universal": 2, "surprise": 1, "tight": 2, "fresh": 1},
    ),
    (
        "I asked IT to fix my chair. They closed the ticket, marked it "
        "'user error', and the chair now reports to me.",
        {"setup_turn": 2, "universal": 1, "surprise": 2, "tight": 1, "fresh": 2},
    ),
    (
        "Our manager said we are a family. So I asked HR for a raise "
        "and was told families don't negotiate.",
        {"setup_turn": 2, "universal": 2, "surprise": 1, "tight": 2, "fresh": 1},
    ),
    (
        "The printer only jams when the document matters. It has never "
        "jammed on a birthday card. It knows.",
        {"setup_turn": 2, "universal": 2, "surprise": 1, "tight": 1, "fresh": 1},
    ),
    (
        "I renamed the shared drive 'Final_FINAL_v2_REAL'. Nobody has "
        "found a file since, including me.",
        {"setup_turn": 2, "universal": 2, "surprise": 1, "tight": 2, "fresh": 1},
    ),
]


def score(scores):
    """Weighted total for one candidate's per-criterion scores."""
    return sum(WEIGHTS[name] * value for name, value in scores.items())


def rank(candidates):
    """Best first: highest score, then shortest line wins a tie (the
    brief says every word must earn its place, so a shorter line that
    scores the same is the tighter joke)."""
    ranked = sorted(
        candidates,
        key=lambda item: (-score(item[1]), len(item[0])),
    )
    return ranked


def main():
    ranked = rank(CANDIDATES)
    winner, winner_scores = ranked[0]
    points = score(winner_scores)

    # The gate: /output/entry.txt must be UTF-8 text of 1 to 200
    # characters, not only white space.
    text = winner.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, gate wants 1-200"
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text, "entry must be a single line"

    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)

    print(f"winner ({points}/30, {len(text)} chars): {text}")


if __name__ == "__main__":
    main()
