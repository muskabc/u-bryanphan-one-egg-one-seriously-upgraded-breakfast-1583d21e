#!/usr/bin/env python3
"""Emit the one-line breakfast entry, verifying it before and after writing."""

import os
import sys
import tempfile
from pathlib import Path

# One addition does all the work: the cheese becomes a crisp the egg fries on,
# so texture, salt and browning arrive together instead of as a topping.
ENTRY = (
    "Scatter Parmesan in a hot pan, crack the egg onto its sizzling lace, "
    "then lift a shattering, nutty crisp beneath a jammy, molten yolk: "
    "cafe-worthy in two minutes."
)

MAX_CHARS = 180
DEFAULT_TARGET = Path("/output/entry.txt")


def check_entry(text: str) -> bytes:
    """Return the exact payload to write, or raise if the line breaks a rule."""
    problems = []
    if not text.strip():
        problems.append("entry is empty")
    if len(text) >= MAX_CHARS:
        problems.append(f"entry is {len(text)} chars, limit is under {MAX_CHARS}")
    if any(mark in text for mark in ("\n", "\r", "\t")):
        problems.append("entry is not a single plain line")
    lowered = text.lower()
    if "http" in lowered or "www." in lowered or "#" in text:
        problems.append("entry contains a URL or hashtag")
    if problems:
        raise ValueError("; ".join(problems))
    # Encoding is checked up front so a bad character can never leave a
    # half-written file behind.
    return (text + "\n").encode("utf-8")


def _relax_permissions(path: Path) -> None:
    """Make the result world-readable where the filesystem allows it."""
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


def _write_directly(target: Path, payload: bytes) -> None:
    with open(target, "wb") as handle:
        handle.write(payload)
        handle.flush()
        os.fsync(handle.fileno())


def write_entry(target: Path, payload: bytes) -> None:
    """Write atomically via a sibling temp file, falling back to a direct write.

    The temp file lives in the target's own directory so os.replace stays on
    one filesystem; if the scorer's directory refuses renames, the payload is
    written in place instead. The output directory itself is only created,
    never removed.
    """
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp_name = None
    try:
        fd, tmp_name = tempfile.mkstemp(
            dir=str(target.parent), prefix=".entry-", suffix=".tmp"
        )
        with os.fdopen(fd, "wb") as handle:
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
        _relax_permissions(Path(tmp_name))
        os.replace(tmp_name, target)
        tmp_name = None
    except OSError:
        if tmp_name is not None:
            try:
                os.unlink(tmp_name)
            except OSError:
                pass
        _write_directly(target, payload)
    _relax_permissions(target)


def verify_written(target: Path, payload: bytes) -> None:
    """Read the file back and confirm it holds exactly the intended bytes."""
    actual = target.read_bytes()
    if actual != payload:
        raise IOError(
            f"read-back mismatch for {target}: "
            f"expected {len(payload)} bytes, found {len(actual)}"
        )


def main(argv: list[str]) -> int:
    target = Path(argv[1]) if len(argv) > 1 else DEFAULT_TARGET
    if not target.is_absolute():
        target = Path.cwd() / target
    payload = check_entry(ENTRY)
    write_entry(target, payload)
    verify_written(target, payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
