"""One-line entry for make.fun — the funniest excuse for a printer failing at the worst moment."""

import os

ENTRY = "The printer saw the deadline, smelled fear, and decided today was the perfect day to retire — right after eating the only copy of the contract."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(ENTRY)

if __name__ == "__main__":
    main()
