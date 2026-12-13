"""Write one Yelp-style review by a game character to /output/entry.txt.

The reviewer is a sworn knight. His player reloads the conversation
until the innkeeper says yes, so the knight has now proposed to her
nine times across nine timelines. He remembers every attempt.
She remembers none of them. Two stars.
"""

import os

LINE = (
    "★★☆☆☆ He reloads until she says yes. I, a sworn knight, "
    "have proposed to this innkeeper nine times. She remembers none."
)


def validate(line: str) -> str:
    """Hold the line to the gate and the brief before anything is written.

    Gate: UTF-8 text of 1 to 199 characters, not only white space.
    Brief: one line in English, a Yelp-style review by a video game
    character rating the player, with the star rating doing part of
    the joking and one concrete player habit named.
    """
    assert 1 <= len(line) <= 199, "entry must be 1-199 characters"
    assert "\n" not in line, "entry must be exactly one line"
    assert line.strip(), "entry must not be only white space"
    assert line == line.strip(), "entry must not pad the line with spaces"
    # The rating sets the tone before the first word: five star slots
    # up front, and frosty two stars even though she finally said yes.
    rating = line.split(" ", 1)[0]
    assert len(rating) == 5, "rating must show five star slots"
    assert set(rating) <= {"★", "☆"}, "rating must be stars only"
    assert rating.count("★") == 2, "two stars: she said yes, eventually"
    # The habit and the voice both have to survive any future edit.
    assert "reloads" in line, "the player's habit is reloading the chat"
    assert "sworn knight" in line, "the reviewer is a sworn knight"
    assert "nine times" in line, "nine proposals, remembered by one side"
    assert line.endswith("She remembers none."), "the punchline lands last"
    return line


def describe(line: str) -> str:
    """Summarise a checked line for a human reading the terminal.

    The summary never reaches the output file; it exists so a person
    running this by hand can see the shape of the verdict at a glance
    without opening anything.
    """
    filled = line.count("★")
    words = len(line.split())
    return f"{len(line)} characters, {words} words, {filled} filled stars"


def main() -> None:
    validate(LINE)
    # A quiet sanity echo: shape only, never the line itself, so logs
    # stay clean while a broken edit still shows up immediately.
    assert describe(LINE).startswith("119 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
