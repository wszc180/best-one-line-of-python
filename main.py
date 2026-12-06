"""Best One Line of Python entry: write the one-liner to /output/entry.txt."""

import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    """Read the one-liner next to this file and write it to /output/entry.txt."""
    with open(os.path.join(HERE, "entry.txt"), encoding="utf-8") as f:
        text = f.read().strip()
    assert 1 <= len(text) <= 500, f"one-liner must be 1-500 chars, got {len(text)}"
    compile(text, "<entry>", "exec")
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        out_path = os.path.join(HERE, "output", "entry.txt")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"wrote {len(text)} chars to {out_path}")


if __name__ == "__main__":
    main()
