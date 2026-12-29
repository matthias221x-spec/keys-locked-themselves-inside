import os

# Why the sentence is built this way:
# - "jingle" is what keys do, so the speaker is unmistakably the keys
#   themselves, not a person making an excuse for them.
# - "the latch clicked" pins the exact instant the door locked, and
#   "about to" makes it a near-miss: they meant to warn you, just too late.
# - The owner had just praised the spare key as "the reliable one," so
#   speaking up right then would have meant admitting they were the
#   unreliable set -- that wounded ego is the real motive for staying quiet.
# - It lands on the flat, deadpan "and I have pride." -- no apology,
#   because the joke is that the keys chose dignity over usefulness.
SENTENCE = (
    "I was about to jingle when the latch clicked, but you'd just called "
    "the spare key 'the reliable one,' and I have pride."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
