import os
from pathlib import Path

TEXT = "My excuse? You poked a stranger, inverted me in the wind, then whispered 'cheap umbrella'—so I chose the lost-and-found."


def main():
    """Write the umbrella's excuse exactly once, with a trailing newline."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(f"{TEXT}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
