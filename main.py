from pathlib import Path


ENTRY = """Dear Sam,
You weren't wasting my evening. I'm glad you called.
After my first wrong-network transfer, I left the laptop open beside the bed. I thought if I caught something changing, I could undo it. I barely slept.
I don't know yet whether we can recover yours. For next time, keep one rule: send a small test amount on the right network and check it reaches the receiving account before sending the rest.
You don't have to make it back tonight. Put the phone down. I'll bring dinner tomorrow, and we can look at the transaction together.
You can call again, even if you've got nothing new to say.
Love,
me"""


def main():
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
