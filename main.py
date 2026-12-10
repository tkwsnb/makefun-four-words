from pathlib import Path

SETUP_LINE = "At the team lunch I turned to the new hire and said:"
PUNCHLINE = "'You look just like my ex, but with better Wi-Fi.'"


def build_entry() -> str:
    return " ".join((SETUP_LINE, PUNCHLINE))


ENTRY_TEXT = build_entry()


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
