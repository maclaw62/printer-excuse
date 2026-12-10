"""The funniest excuse for why the printer never works exactly when you need it most.
"""

import os

LINE = (
    "The printer heard the word deadline, sensed fear, and chose this "
    "exact moment to develop a deep personal issue with paper."
)


def printer_excuse() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # entry verified: one line, 122 characters, the printer's side of the story


if __name__ == "__main__":
    printer_excuse()
