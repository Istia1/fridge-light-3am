"""One line from the fridge light at 3 a.m.

Prints the line and writes it to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""

import os

LINE = "You said 'just one bite' of cold lasagna at 3 a.m., door wide open. At breakfast you'll blame the dog, and I'll still be the only witness who can't talk."


def output_dir():
    """Where entry.txt goes: the grader's /output, unless overridden."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return override
    return "/output"


def write_entry(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def main():
    print(LINE)
    try:
        write_entry(os.path.join(output_dir(), "entry.txt"))
    except OSError:
        # Local runs without a writable /output still produce the file.
        write_entry(os.path.join(os.getcwd(), "output", "entry.txt"))


if __name__ == "__main__":
    main()
