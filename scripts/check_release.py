"""Validate a release tag and, after building, the coordinated release files."""
import argparse
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("tag")
    parser.add_argument("--dist", type=Path)
    args = parser.parse_args()
    version = (Path(__file__).resolve().parents[1] / "VERSION").read_text().strip()
    if not version or args.tag != f"v{version}":
        parser.exit(1, f"Tag {args.tag!r} must equal v{version} (from VERSION)\n")
    if args.dist is not None:
        expected = {
            f"{package}-{version}{suffix}"
            for package in ("graphsight_pro", "graphsight_pro_langgraph")
            for suffix in (".tar.gz", "-py3-none-any.whl")
        }
        actual = {entry.name for entry in args.dist.iterdir()}
        if actual != expected:
            parser.exit(1, f"Missing: {sorted(expected - actual)}; unexpected: {sorted(actual - expected)}\n")


if __name__ == "__main__":
    main()
