#!/usr/bin/env python3
"""
Glassbox v2 System Atlas Compiler
Copyright (c) 2026 Haniel Cal (https://hanielcal.com) — MIT License

Validates a canonical atlas.json (structural + explanatory depth gates) and
compiles it into a single, zero-dependency, offline-ready Apple-minimal HTML
System Atlas using templates/atlas-shell.html.

Pure Python 3 standard library — zero external dependencies.
"""

from __future__ import annotations

import argparse
import html
import json
import sys
from pathlib import Path

from validate_map import validate_atlas

DATA_SENTINEL = "/*__ATLAS_DATA__*/null/*__END_ATLAS_DATA__*/"
TITLE_SENTINEL = "{{PAGE_TITLE}}"


def safe_script_json(data: object) -> str:
    """Serialize JSON safely for inline <script> injection (prevents </script> breakouts)."""
    raw = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return (
        raw.replace("</", "<\\/")
        .replace("\u2028", "\\u2028")
        .replace("\u2029", "\\u2029")
    )


def format_page_title(raw_title: str) -> str:
    title = (raw_title or "System Atlas").strip()
    if "system atlas" in title.lower():
        return title
    return f"{title} — System Atlas"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Compile a validated Glassbox atlas.json into a standalone System Atlas HTML file."
    )
    parser.add_argument("input", type=Path, help="Path to atlas.json")
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        required=True,
        help="Output path for the generated standalone .html file",
    )
    parser.add_argument(
        "--template",
        type=Path,
        default=Path(__file__).resolve().parent.parent / "templates" / "atlas-shell.html",
        help="Optional custom HTML shell template path",
    )
    parser.add_argument(
        "--skip-validate",
        action="store_true",
        help="Skip schema and depth validation (not recommended)",
    )
    args = parser.parse_args()

    if not args.input.is_file():
        print(f"ERROR: Input file not found: {args.input}", file=sys.stderr)
        return 1
    if not args.template.is_file():
        print(f"ERROR: Template not found: {args.template}", file=sys.stderr)
        return 1

    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"ERROR: Invalid JSON in {args.input}: {exc}", file=sys.stderr)
        return 1

    if not args.skip_validate:
        errors, warnings, stats = validate_atlas(data)
        for w in warnings:
            print(f"WARN:  {w}")
        if errors:
            for e in errors:
                print(f"ERROR: {e}", file=sys.stderr)
            print(
                f"\nBuild aborted: {len(errors)} validation error(s). Deepen or fix atlas.json and retry.",
                file=sys.stderr,
            )
            return 1
    else:
        _, _, stats = validate_atlas(data)

    template = args.template.read_text(encoding="utf-8")
    if DATA_SENTINEL not in template:
        print(f"ERROR: Template missing sentinel {DATA_SENTINEL}", file=sys.stderr)
        return 1

    page_title = format_page_title(data.get("meta", {}).get("title") or "System Atlas")
    compiled = template.replace(TITLE_SENTINEL, html.escape(page_title))
    compiled = compiled.replace(DATA_SENTINEL, safe_script_json(data), 1)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(compiled, encoding="utf-8")

    size_kb = args.output.stat().st_size / 1024
    st = stats["status"]
    print(
        f"Built {args.output} ({size_kb:.1f} KB) — "
        f"{stats['nodes']} nodes ({stats['hubs']} hubs, "
        f"{stats['behaviors']} behaviors, {stats['code_snippets']} code snippets | "
        f"{st['built']} built, {st['wip']} partial, {st['planned']} planned), "
        f"{stats['edges']} edges, {stats['pillars']} pillars, "
        f"{stats['workflows']} workflows, {stats['loops']} loops, "
        f"{stats['failures']} failure modes."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
