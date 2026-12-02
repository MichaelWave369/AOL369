"""Local, non-executing AOL369 CLI."""
import argparse
import json
import sys
from pathlib import Path

from . import MAX_BYTES, demo, verify


def main():
    parser = argparse.ArgumentParser(description="AOL369: You've got agents!")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("demo", help="emit a synthetic continuity capsule")
    check = sub.add_parser("verify", help="validate a local capsule as data")
    check.add_argument("path", type=Path)
    check.add_argument("--expected-digest")
    args = parser.parse_args()
    try:
        if args.command == "demo":
            output = demo()
        else:
            if args.path.is_symlink() or not args.path.is_file():
                raise ValueError("regular capsule file required")
            with args.path.open("rb") as stream:
                output = verify(stream.read(MAX_BYTES + 1), args.expected_digest)
        print(json.dumps(output, sort_keys=True, separators=(",", ":")))
        return 0
    except (ValueError, OSError) as exc:
        print(f"AOL369: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
