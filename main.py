"""A courtroom verdict smuggled into a friends' group chat.

Group threads rarely argue about what they claim to argue
about; underneath the caps lock there is usually one small
decision nobody wants to make. This entry answers with a
fake court ruling that handles all three layers at once.
It acquits everybody, so no participant has to lose face in
front of the group. It decides the buried question outright,
dinner on Friday at seven, so the thread gains a plan. And
it fines the one behaviour that resurrects settled fights,
quoting your own old message back at everyone, with a
dessert bill. Twenty-five words at most, no exclamation
marks, delivered deadpan, because authority in a chat comes
from sounding finished rather than sounding loud.
"""

from pathlib import Path

ENTRY = "Ruling from the group-chat court: nobody is wrong, dinner is Friday at seven, and anyone who replies 'per my last message' buys dessert."


def verdict_opens(text: str) -> bool:
    """Check the reply begins by announcing the court's ruling.

    Form matters here: a message that opens as a ruling is
    received as an ending, while the same words buried mid
    paragraph would be received as one more opinion.
    """
    return text.startswith("Ruling from the group-chat court:")


def everyone_acquitted(text: str) -> bool:
    """Check the verdict declares that nobody was wrong.

    Arguments persist while a winner is still available, so
    the ruling removes the trophy entirely by acquitting
    every participant in a single clause.
    """
    return "nobody is wrong" in text


def dinner_is_decided(text: str) -> bool:
    """Check the hidden decision comes out settled, with a time.

    Friday at seven is specific enough to put in a calendar,
    which is the point: vague peace treaties get relitigated,
    but a booked dinner simply gets attended.
    """
    return "dinner is Friday at seven" in text


def relapse_costs_dessert(text: str) -> bool:
    """Check quoting an old message back triggers the dessert fine.

    Every group has one member who reopens verdicts with a
    screenshot of an earlier message; pricing that move at
    a round of dessert makes peace the cheaper option.
    """
    return "'per my last message' buys dessert." in text


def tone_stays_deadpan(text: str) -> bool:
    """Check there is not a single exclamation mark anywhere.

    Exclamation marks are how chat arguments breathe, so a
    ruling that contains none sounds like it comes from
    outside the fight rather than from its loudest member.
    """
    return "!" not in text


def within_the_word_cap(text: str) -> bool:
    """Check one line, at most twenty-five words, full stop ending.

    Brevity is what makes the reply paste-able in the half
    second before someone else posts, so this helper counts
    the words and rejects line breaks outright.
    """
    cleaned = text.strip()
    return "\n" not in cleaned and cleaned.endswith(".") and len(cleaned.split()) <= 25


def clerks_closing() -> str:
    """Return the clerk's one-line notice after the verdict lands.

    Courts close sessions, and chats need the same ritual:
    the notice declares the matter adjourned until Friday
    and redirects any remaining energy toward the menu.
    """
    return "Session closed until Friday; any appeals may be filed as dessert orders."


def main() -> None:
    assert verdict_opens(ENTRY), "the ruling must open the reply"
    assert everyone_acquitted(ENTRY), "everyone must be acquitted"
    assert dinner_is_decided(ENTRY), "dinner must be fixed for Friday at seven"
    assert relapse_costs_dessert(ENTRY), "the relapse reply must cost dessert"
    assert tone_stays_deadpan(ENTRY), "no exclamation marks allowed"
    assert within_the_word_cap(ENTRY), "one line, at most 25 words"
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(clerks_closing())


if __name__ == "__main__":
    main()
