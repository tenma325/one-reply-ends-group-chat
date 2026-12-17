# The One Reply That Ends Any Group-Chat Argument

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/tenma325/one-reply-ends-group-chat/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/tenma325/one-reply-ends-group-chat/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)

This repository holds my entry for the make.fun bounty [The One Reply That Ends Any Group-Chat Argument](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26).

**Entry:** Ruling from the group-chat court: nobody is wrong, dinner is Friday at seven, and anyone who replies 'per my last message' buys dessert.

## Why this reply ends it

Group-chat arguments rarely end because someone wins; they end when winning stops being available. This reply poses as a court ruling, declares nobody wrong so every fighter keeps their dignity, and quietly settles the decision the fight was hiding — dinner, Friday, seven. The dessert penalty is the enforcement clause: the classic relapse move, quoting your own earlier message back at the group, now costs the person who tries it a round of dessert.

## Adjournment matters too

A verdict alone can still be appealed in the replies, so the program prints a clerk's adjournment note after the entry: court is adjourned until Friday, and the only motion still accepted is a dessert order. Closing the session, not just winning the argument, is what keeps the thread quiet until everyone is actually eating.

## How the reply is checked

Before writing, the program verifies the ruling opens the message, that nobody is declared wrong, and that the dinner decision is fixed for Friday at seven. It also checks the dessert penalty is attached to the quoted relapse reply, counts the words against the bounty's 25-word limit, and rejects anything that is not a single line ending in a full stop.

## Running it

```bash
python3 main.py
```

Running the program writes the entry, followed by a newline, to `/output/entry.txt`, prints the same reply to standard output, and closes with the adjournment note.

## License

MIT — see `LICENSE`.
