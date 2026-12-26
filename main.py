import os
from pathlib import Path

LINE = "Nine more minutes and you can tell everyone you woke me at seven\u2014I'll back you up."


def write_entry(line, output_dir):
    """Validate and write a single line to entry.txt in output_dir."""
    if not isinstance(line, str):
        raise TypeError("line must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("line must not contain line breaks")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line must be 1-160 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("line must contain non-whitespace characters")
    directory = Path(output_dir)
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_text(line, encoding="utf-8", newline="")


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(LINE, output_dir)


if __name__ == "__main__":
    main()
