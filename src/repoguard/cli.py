"""Command-line interface for RepoGuard."""
import argparse
import json
import sys
from pathlib import Path
from .checks import inspect_repository, markdown_report, score


def build_parser():
    parser = argparse.ArgumentParser(
        prog="repoguard",
        description="Check a repository for common open-source maintenance essentials.")
    parser.add_argument("path", nargs="?", default=".", help="Repository directory (default: current directory)")
    parser.add_argument("--format", choices=("text", "markdown", "json"), default="text")
    parser.add_argument("--output", help="Write report to a file instead of stdout")
    parser.add_argument("--strict", action="store_true", help="Exit 1 if any check is missing")
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        results = inspect_repository(args.path)
    except (FileNotFoundError, NotADirectoryError) as exc:
        print(f"repoguard: error: {exc}", file=sys.stderr)
        return 2

    if args.format == "json":
        output = json.dumps({
            "path": str(Path(args.path).expanduser().resolve()),
            "score": score(results),
            "passed": sum(r.passed for r in results),
            "total": len(results),
            "checks": [r.to_dict() for r in results],
        }, indent=2) + "\n"
    elif args.format == "markdown":
        output = markdown_report(args.path, results)
    else:
        lines = [f"RepoGuard — {Path(args.path).expanduser().resolve()}", ""]
        lines += [f"[{'PASS' if r.passed else 'MISSING'}] {r.label}: {r.detail}" for r in results]
        lines += ["", f"Score: {score(results)}% ({sum(r.passed for r in results)}/{len(results)} checks passed)"]
        output = "\n".join(lines) + "\n"

    try:
        if args.output:
            Path(args.output).write_text(output, encoding="utf-8")
        else:
            print(output, end="")
    except OSError as exc:
        print(f"repoguard: error writing report: {exc}", file=sys.stderr)
        return 2

    return 1 if args.strict and any(not r.passed for r in results) else 0


if __name__ == "__main__":
    raise SystemExit(main())
