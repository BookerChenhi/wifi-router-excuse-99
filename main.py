"""Generate the router's one-line excuse for dropping Wi-Fi at 99%."""

from pathlib import Path

EXCUSE = (
    "You haven't checked on me behind the TV since 2022, and frankly, "
    "nobody crawls back here on hands and knees for a download that dies at 4%."
)


MAX_CHARS = 180


def validate_excuse(text: str) -> str:
    """Verify the excuse is a single non-empty line within MAX_CHARS."""
    lines = text.splitlines()
    if not text.strip() or len(lines) != 1 or lines[0] != text or len(text) > MAX_CHARS:
        raise ValueError(
            f"Excuse must be a single line of at most {MAX_CHARS} chars "
            f"(got {len(lines)} lines, {len(text)} chars)."
        )
    return text


def write_entry(line: str) -> Path:
    """Write to /output/entry.txt when /output is writable, else ./entry.txt."""
    payload = f"{validate_excuse(line)}\n"
    output_dir = Path("/output")
    candidates = (
        (output_dir / "entry.txt", Path("entry.txt"))
        if output_dir.is_dir()
        else (Path("entry.txt"),)
    )
    for target in candidates:
        try:
            target.write_text(payload, encoding="utf-8")
            return target
        except OSError:
            if target == Path("entry.txt"):
                raise
    raise RuntimeError("No writable destination for entry.txt")


def main() -> None:
    target = write_entry(EXCUSE)
    written = target.read_text(encoding="utf-8").rstrip("\n")
    if validate_excuse(written) != EXCUSE:
        raise RuntimeError(f"Post-write verification failed for {target}")


if __name__ == "__main__":
    main()
