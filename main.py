"""Entry for make.fun's "The Solana One-Liner Open".

The whole entry is one line, written to /output/entry.txt where the
sealed scorer and the model judge read it:

    Solana is money at internet speed: send value to anyone on Earth in under a second, for less than a cent - no bank, no waiting room, no permission slip.

One pitch, no scaffolding: the program exists only to put that sentence
in the file, byte for byte, every run. Settled before the ink dried.
"""
import os

LINE = "Solana is money at internet speed: send value to anyone on Earth in under a second, for less than a cent - no bank, no waiting room, no permission slip."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
