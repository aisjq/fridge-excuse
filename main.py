"""The 2 AM Fridge Excuse: one line, under 15 words, in the fridge's voice."""

import os

# Final: the door seal is fridge hardware doing its job; the broken
# "just one bite" seal is the human's. Ten words, every one earning its place.
LINE = "My door seal held. Your 'just one bite' seal didn't."


def main() -> None:
    print(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
