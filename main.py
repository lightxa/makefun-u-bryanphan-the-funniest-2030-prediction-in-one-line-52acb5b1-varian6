"""Write one funny, realistic, wholesome 2030 prediction.

The joke stays in ordinary office life: a capable printer with counted
abilities, undone by one familiar green button.
"""

ENTRY = (
    "In 2030, our office printer will clear 9 jams, order its own toner, "
    "apologize in 3 languages, and still blink until a human presses "
    "the green button."
)


import os


def main():
    """Write the prediction to the harness output path when available."""
    output_dir = "/output"
    if os.path.isdir(output_dir) and os.access(output_dir, os.W_OK):
        target = os.path.join(output_dir, "entry.txt")
    else:
        target = os.path.join(os.getcwd(), "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
