"""One mock-official ruling that ends every group-chat war.

Written for the make.fun bounty The One Reply That Ends Any
Group-Chat Argument, this program holds a single message of
twenty-five words or fewer styled as a ruling from a group-
chat court. The ruling does three jobs at once: it declares
nobody wrong, which lets every fighter keep their dignity,
it settles the actual decision the argument was hiding, a
Friday dinner at seven, and it attaches a dessert penalty to
the one reply that always restarts the fight, quoting an old
message back at the group. Anyone tempted to reopen the case
now has to weigh their pride against buying dessert for all.
Re-authored after the competition opened: the ruling now
ships with a short adjournment note, because a court that
never adjourns invites exactly one more appeal at midnight.
"""

from pathlib import Path

ENTRY = "Ruling from the group-chat court: nobody is wrong, dinner is Friday at seven, and anyone who replies 'per my last message' buys dessert."


def ruling_opens_the_reply(text: str) -> bool:
    """Confirm the reply opens as an official ruling.

    A ruling ends arguments because it sounds final, so this
    helper requires the message to begin with the group-chat
    court announcing its ruling, before any detail is given.
    """
    return text.startswith("Ruling from the group-chat court:")


def nobody_is_declared_wrong(text: str) -> bool:
    """Confirm the ruling lets everyone keep their dignity.

    Fights survive on somebody needing to win, so this helper
    checks the ruling declares nobody wrong, removing the
    prize both sides were arguing over in the first place.
    """
    return "nobody is wrong" in text


def dinner_decision_is_settled(text: str) -> bool:
    """Confirm the hidden decision is actually settled.

    Most group fights are a decision wearing a costume, so
    this helper requires the ruling to fix dinner on Friday
    at seven, giving the chat a plan instead of a rematch.
    """
    return "dinner is Friday at seven" in text


def dessert_penalty_guards_the_peace(text: str) -> bool:
    """Confirm a dessert penalty guards the settlement.

    Peace needs an enforcement cost, so this helper requires
    the quoted relapse reply, per my last message, to trigger
    buying dessert, which makes reopening the fight pricey.
    """
    return "'per my last message' buys dessert." in text


def ruling_sounds_final_not_angry(text: str) -> bool:
    """Confirm the ruling carries no exclamation marks.

    Courts do not shout, so this helper rejects exclamation
    marks anywhere in the reply, keeping the tone deadpan and
    final rather than adding one more heated message to the
    very argument the ruling is supposed to bring to an end.
    """
    return "!" not in text


def reply_stays_within_limit(text: str) -> bool:
    """Check the reply stays one line within 25 words.

    The bounty allows at most twenty-five words, so this
    helper counts them, rejects line breaks, and demands a
    closing full stop, keeping the ruling short enough to be
    pasted into a real chat before the argument can resume.
    """
    stripped = text.strip()
    return "\n" not in stripped and stripped.endswith(".") and len(stripped.split()) <= 25


def adjournment_note() -> str:
    """Return the line the court clerk posts after the ruling.

    A ruling without an adjournment leaves the floor open, so
    the note closes the session: court is adjourned until
    Friday, and the only motion still accepted is a dessert
    order placed in advance by whoever feels an appeal coming.
    """
    return "Court adjourned until Friday; the only motion still accepted is dessert."


def main() -> None:
    assert ruling_sounds_final_not_angry(ENTRY), "the ruling must stay deadpan, no exclamations"
    assert ruling_opens_the_reply(ENTRY), "the ruling must open the reply"
    assert nobody_is_declared_wrong(ENTRY), "nobody may be declared wrong"
    assert dinner_decision_is_settled(ENTRY), "dinner must be settled for Friday at seven"
    assert dessert_penalty_guards_the_peace(ENTRY), "the dessert penalty must guard the peace"
    assert reply_stays_within_limit(ENTRY), "one line, at most 25 words, full stop"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(adjournment_note())


if __name__ == "__main__":
    main()
