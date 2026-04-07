"""Command-line entry point for my_advanced_lib."""

from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path

from my_advanced_lib.core.generators import DataPipeline, fibonacci_generator


def build_parser() -> argparse.ArgumentParser:
    """Build command-line argument parser."""
    parser = argparse.ArgumentParser(prog="my-advanced-lib", description="Advanced Python Library CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    fib = sub.add_parser("fibonacci", help="Print first N Fibonacci numbers")
    fib.add_argument("--count", type=int, default=10)

    preview = sub.add_parser("preview", help="Preview first records from a file")
    preview.add_argument("path", type=Path)
    preview.add_argument("--limit", type=int, default=5)

    return parser


def main() -> int:
    """Run CLI commands."""
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "fibonacci":
        if args.count <= 0:
            parser.error("--count must be > 0")
        values = list(itertools.islice(fibonacci_generator(), args.count))
        print(json.dumps(values))
        return 0

    if args.command == "preview":
        pipeline = DataPipeline()
        rows = list(itertools.islice(pipeline.process_large_file(args.path), args.limit))
        print(json.dumps(rows, indent=2))
        return 0

    parser.error("Unknown command")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
