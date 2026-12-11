# You Can Call Again

[![make.fun](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b.svg)](https://make.fun/c/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![rank](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/didinska21/letter-friend-crypto-1212/rank.svg)](https://make.fun/c/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![reward](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/didinska21/letter-friend-crypto-1212/reward.svg)](https://make.fun/c/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)

## Entry

> Dear Sam,
> You weren't wasting my evening. I'm glad you called.
> After my first wrong-network transfer, I left the laptop open beside the bed. I thought if I caught something changing, I could undo it. I barely slept.
> I don't know yet whether we can recover yours. For next time, keep one rule: send a small test amount on the right network and check it reaches the receiving account before sending the rest.
> You don't have to make it back tonight. Put the phone down. I'll bring dinner tomorrow, and we can look at the transaction together.
> You can call again, even if you've got nothing new to say.
> Love,
> me

Character count: **607** excluding the trailing newline. Limit: **700** characters.

## Run

```sh
python3 main.py
```

Writes the letter with a trailing newline to `/output/entry.txt`, creating `/output` if needed.

## Verification

Ran `python3 main.py` locally: `/output/entry.txt` is 608 bytes — the 607-character letter plus one trailing newline, inside the 700-character limit. Output is deterministic; no network, no randomness, stdlib only.
