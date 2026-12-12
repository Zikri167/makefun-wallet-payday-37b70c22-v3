import os
import stat

LINE = "I had a savings era from 7:04am to 7:19pm; then a $188.57 vet bill for one (1) swallowed corn cob left me $3.41, holding the receipt like a diploma."


def main() -> None:
    assert 1 <= len(LINE) <= 200
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
