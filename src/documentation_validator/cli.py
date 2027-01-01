"""Command-line interface for the read-only local validator."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .engine import config_check, load_baseline, resolve_profile, result_document, validate_repository


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="documentation-validator")
    sub = parser.add_subparsers(dest="command", required=True)
    validate = sub.add_parser("validate", help="scan a repository without modifying it")
    validate.add_argument("repository", type=Path)
    validate.add_argument("--output", type=Path)
    validate.add_argument("--profile", default="auto")
    validate.add_argument("--domain", help="resolved repository domain, for example Organizational or Software")
    validate.add_argument("--topology", default="single-component")
    validate.add_argument("--visibility", default="unknown")
    validate.add_argument("--lifecycle", default="active")
    validate.add_argument("--optional-document", action="append", default=[])
    validate.add_argument("--warning-mode", action="store_true", help="return success for unresolved/manual findings")
    config = sub.add_parser("config-check", help="validate a configuration file")
    config.add_argument("config", type=Path)
    sub.add_parser("baseline-check", help="validate canonical catalog integrity")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.command == "config-check":
            print(json.dumps(config_check(args.config), indent=2))
            return 0
        if args.command == "baseline-check":
            data = load_baseline()
            print(json.dumps({key: len(value) for key, value in data.items()}, indent=2))
            return 0
        profile = resolve_profile(args.repository, domain=args.domain, topology=args.topology,
                                  visibility=args.visibility, lifecycle=args.lifecycle,
                                  optional_documents=set(args.optional_document))
        results = validate_repository(args.repository, profile=profile)
        document = result_document(results, args.profile)
        rendered = json.dumps(document, indent=2, ensure_ascii=False)
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(rendered + "\n", encoding="utf-8")
        else:
            print(rendered)
        has_fail = any(item.compliance_status == "FAIL" for item in results)
        has_unresolved = any(item.compliance_status == "UNRESOLVED" for item in results)
        if has_fail:
            return 2
        if has_unresolved and not args.warning_mode:
            return 1
        return 0
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 3


if __name__ == "__main__":
    raise SystemExit(main())
