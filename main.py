import os

TEXT = "My excuse? You poked a stranger, inverted me in the wind, then whispered 'cheap umbrella'—so I chose the lost-and-found."


def main():
    """Write the umbrella's excuse exactly once, with a trailing newline."""
    path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "."), "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
