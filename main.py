import os

ENTRY = (
    "Oops, sent 'your brother owes me $300' to the family chat, not him. "
    "He left. Now you owe me $300. Love you. —Mom"
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
