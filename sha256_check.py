#!/usr/bin/env python3
"""sha256-check: compute and verify SHA-256 checksums for files."""

from __future__ import annotations

import argparse
import hashlib
import sys
from pathlib import Path

CHUNK_SIZE = 1024 * 1024


def sha256_file(path: Path) -> str:
    """Return the hex SHA-256 digest of a file."""
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(CHUNK_SIZE), b""):
            digest.update(chunk)
    return digest.hexdigest()


def hash_files(paths: list[str], output: str | None = None) -> None:
    """Print or write '<digest>  <path>' lines for each file."""
    lines = [f"{sha256_file(Path(raw))}  {raw}" for raw in paths]
    if output:
        Path(output).write_text("\n".join(lines) + "\n", encoding="utf-8")
    else:
        print("\n".join(lines))


def verify_checksums(checksum_file: Path) -> int:
    """Verify files listed in a checksum file and return the failure count."""
    failures = 0
    base = checksum_file.parent
    for raw_line in checksum_file.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        expected, sep, name = line.partition("  ")
        if not sep or not name:
            print(f"malformed line: {raw_line}", file=sys.stderr)
            failures += 1
            continue
        path = Path(name)
        if not path.is_absolute():
            path = base / path
        if not path.is_file():
            print(f"{name}: MISSING")
            failures += 1
            continue
        if sha256_file(path) == expected.strip().lower():
            print(f"{name}: OK")
        else:
            print(f"{name}: FAILED")
            failures += 1
    return failures


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Compute and verify SHA-256 checksums for files."
    )
    parser.add_argument("files", nargs="*", help="files to hash")
    parser.add_argument(
        "-c", "--check", metavar="FILE", help="verify files listed in a checksum file"
    )
    parser.add_argument(
        "-o",
        "--output",
        metavar="FILE",
        help="write checksums to FILE instead of stdout",
    )
    args = parser.parse_args(argv)

    if args.check:
        if args.files:
            parser.error("--check cannot be combined with file arguments")
        return 1 if verify_checksums(Path(args.check)) else 0

    if not args.files:
        parser.error("provide at least one file to hash (or use --check)")
    hash_files(args.files, output=args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
