#!/usr/bin/env python3
"""Zero-dependency CLI browser, markdown renderer, and prompt linter for MAGI 2.

Usage examples:
  python3 scripts/build_prompt.py --list
  python3 scripts/build_prompt.py --category audio-dialogue
  python3 scripts/build_prompt.py --show multi-shot-night-market
  python3 scripts/build_prompt.py --lint "Wide shot of a rainy street... Audio: rain, traffic."
  python3 scripts/build_prompt.py --validate-dataset
  python3 scripts/build_prompt.py --render-markdown
  python3 scripts/build_prompt.py --list-cases --category audio-dialogue
  python3 scripts/build_prompt.py --show-case x-2125373412910747712
  python3 scripts/build_prompt.py --validate-cases
  python3 scripts/build_prompt.py --render-cases
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "prompts.json"
CASES_PATH = ROOT / "data" / "cases.json"

CAMERA_TERMS = (
    "wide", "close-up", "close up", "medium", "macro", "aerial", "tracking",
    "dolly", "tripod", "handheld", "pan", "crane", "orbital", "overhead",
    "low-angle", "static", "locked", "push-in", "pull-back", "parallax",
)
AUDIO_TERMS = (
    "audio:", "sound", "foley", "voice", "whisper", "music", "rain",
    "wind", "ticking", "chatter", "hum", "clink", "sizzle", "silence",
    "room tone", "ambience", "ambient", "no background music",
)
STYLE_2D_TERMS = ("2d", "cel-shaded", "anime", "hand-drawn", "cartoon", "illustration")
STYLE_PHOTO_TERMS = ("35mm", "16mm", "photorealistic", "kodak", "dslr", "cinema lens")


def load_data() -> dict:
    with DATA_PATH.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def load_cases() -> dict:
    with CASES_PATH.open("r", encoding="utf-8") as fh:
        return json.load(fh)


REQUIRED_CASE_FIELDS = (
    "id", "title", "category", "prompt", "source_type", "source_url", "author", "highlight",
)


def validate_cases(cdata: dict) -> int:
    """Provenance and sanity checks for data/cases.json. Returns the error count."""
    valid_cats = {c["slug"] for c in cdata["categories"]}
    seen: set[str] = set()
    errors = 0
    for item in cdata["cases"]:
        cid = item.get("id", "")
        for field in REQUIRED_CASE_FIELDS:
            if not item.get(field):
                print(f"[ERROR] {cid or '?'}: missing field {field!r}")
                errors += 1
        if cid in seen:
            print(f"[ERROR] duplicate case id: {cid}")
            errors += 1
        seen.add(cid)
        if item.get("category") not in valid_cats:
            print(f"[ERROR] {cid}: unknown category {item.get('category')!r}")
            errors += 1
        if not str(item.get("source_url", "")).startswith("https://"):
            print(f"[ERROR] {cid}: source_url must be an https link")
            errors += 1
        if len(item.get("prompt", "")) > 20000:
            print(f"[ERROR] {cid}: prompt exceeds 20,000 characters")
            errors += 1
    print(f"Validated {len(cdata['cases'])} cases: {errors} errors.")
    return errors


def render_case_files(cdata: dict) -> list[Path]:
    written: list[Path] = []
    by_cat: dict[str, list[dict]] = {c["slug"]: [] for c in cdata["categories"]}
    for item in cdata["cases"]:
        by_cat.setdefault(item["category"], []).append(item)
    for meta in cdata["categories"]:
        items = by_cat[meta["slug"]]
        out_path = ROOT / meta["file"]
        out_path.parent.mkdir(parents=True, exist_ok=True)
        lines = [
            f"# {meta['title']}",
            "",
            meta["description"],
            "",
            f"> Cases in this section: **{len(items)}** &middot; Prompts are quoted verbatim from the linked sources; copyright stays with the original authors (see [cases/README.md](./README.md)).",
            "",
            "---",
            "",
        ]
        for idx, c in enumerate(items, start=1):
            facts = [f"**Mode:** `{c['mode'] or 'not stated'}`"]
            facts.append(f"**Duration:** `{str(c['duration_seconds']) + 's' if c.get('duration_seconds') else 'not stated'}`")
            facts.append(f"**Aspect Ratio:** `{c.get('aspect_ratio') or 'not stated'}`")
            facts.append(f"**Language:** `{c['language']}`")
            lines.extend([
                f"## {idx}. {c['title']} (`{c['id']}`)",
                "",
                "- " + " &middot; ".join(facts),
                f"- **Source:** [{c['source_url']}]({c['source_url']}) &middot; **Author:** {c['author']}"
                + (f" &middot; **Posted:** {c['posted']}" if c.get("posted") else ""),
            ])
            m = c.get("metrics")
            if m and m.get("likes") is not None:
                lines.append(
                    f"- **Engagement (checked {m['checked']}):** {m['likes']} likes"
                    + (f", {m['bookmarks']} bookmarks" if m.get("bookmarks") is not None else "")
                    + (f", {m['impressions']:,} impressions" if m.get("impressions") else "")
                )
            if c.get("prompt_source_url") and c["prompt_source_url"] != c["source_url"]:
                lines.append(f"- **Prompt posted at:** {c['prompt_source_url']}")
            lines.extend(["", "```text", c["prompt"], "```", "", f"**Why it works:** {c['highlight']}", ""])
        lines.extend([
            "---",
            "",
            "Back to [Cases index](./README.md) · [English README](../README.md) · [简体中文 README](../README.zh-CN.md)",
            "",
        ])
        out_path.write_text("\n".join(lines), encoding="utf-8")
        written.append(out_path)
    return written


def lint_prompt(prompt: str) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    text = prompt.strip()
    lower = text.lower()

    if not text:
        return ["Prompt is empty."], []
    if len(text) > 20000:
        errors.append(f"Exceeds MAGI 2's 20,000-character limit ({len(text)} chars).")
    if len(text) < 40:
        warnings.append("Prompt is very short (<40 chars); add explicit camera, motion, and audio cues.")

    if not any(term in lower for term in CAMERA_TERMS):
        warnings.append("No explicit shot scale or camera movement detected (e.g., wide shot, locked tripod, slow dolly).")

    if not any(term in lower for term in AUDIO_TERMS):
        warnings.append("No audio cues detected — MAGI 2 may output near-silent room tone. Add an 'Audio:' line.")

    quotes = re.findall(r'"([^"]+)"', text)
    for line in quotes:
        word_count = len(line.split())
        if word_count > 14:
            warnings.append(
                f"Spoken dialogue ({word_count} words) may feel rushed in a 5-second clip: \"{line[:48]}...\""
            )

    has_2d = any(term in lower for term in STYLE_2D_TERMS)
    has_photo = any(term in lower for term in STYLE_PHOTO_TERMS)
    if has_2d and has_photo and "no photorealistic" not in lower:
        warnings.append("Mixed 2D/anime and photorealistic camera tags detected — pick one medium for style stability.")

    return errors, warnings


def render_markdown_files(data: dict) -> list[Path]:
    written: list[Path] = []
    cats = {c["slug"]: c for c in data["categories"]}
    by_cat: dict[str, list[dict]] = {slug: [] for slug in cats}
    for item in data["templates"]:
        by_cat.setdefault(item["category"], []).append(item)

    for slug, meta in cats.items():
        items = by_cat.get(slug, [])
        out_path = ROOT / meta["file"]
        out_path.parent.mkdir(parents=True, exist_ok=True)
        lines = [
            f"# {meta['title']}",
            "",
            meta["description"],
            "",
            f"> Total templates in this section: **{len(items)}** &middot; Test live on [Try MAGI-2]({data['playground_url']})",
            "",
            "---",
            "",
        ]
        for idx, t in enumerate(items, start=1):
            lines.extend([
                f"## {idx}. {t['title']} (`{t['id']}`)",
                "",
                f"- **Mode:** `{t['mode']}` &middot; **Duration:** `{t['duration_hint']}` &middot; **Aspect Ratio:** `{t['aspect_ratio']}`",
                f"- **Best for:** {t['best_for']}",
                "",
                "```text",
                t["prompt"],
                "```",
                "",
                f"**Why it works:** {t['notes']}",
                "",
            ])
        lines.extend([
            "---",
            "",
            "Back to [English README](../README.md) · [简体中文 README](../README.zh-CN.md) · [Try MAGI-2 Playground](https://trymagi2.com/)",
            "",
        ])
        out_path.write_text("\n".join(lines), encoding="utf-8")
        written.append(out_path)
    return written


def main() -> int:
    parser = argparse.ArgumentParser(description="MAGI 2 Prompt Templates CLI & Linter")
    parser.add_argument("--list", action="store_true", help="List all prompt templates")
    parser.add_argument("--category", help="Filter templates by category slug")
    parser.add_argument("--show", help="Print a copy-ready prompt by template ID")
    parser.add_argument("--lint", help="Lint a custom MAGI 2 prompt string")
    parser.add_argument("--validate-dataset", action="store_true", help="Validate all entries in data/prompts.json")
    parser.add_argument("--render-markdown", action="store_true", help="Regenerate templates/*.md from data/prompts.json")
    parser.add_argument("--list-cases", action="store_true", help="List community cases (combine with --category)")
    parser.add_argument("--show-case", help="Print a case prompt by ID")
    parser.add_argument("--validate-cases", action="store_true", help="Validate data/cases.json provenance fields")
    parser.add_argument("--render-cases", action="store_true", help="Regenerate cases/*.md from data/cases.json")
    args = parser.parse_args()

    if args.validate_cases:
        return 1 if validate_cases(load_cases()) else 0
    if args.render_cases:
        paths = render_case_files(load_cases())
        print(f"Rendered {len(paths)} case files:")
        for p in paths:
            print(f"  - {p.relative_to(ROOT)}")
        return 0
    if args.show_case:
        for c in load_cases()["cases"]:
            if c["id"] == args.show_case:
                print(f"# {c['title']} ({c['id']})")
                print(f"# Source: {c['source_url']} | Author: {c['author']}\n")
                print(c["prompt"])
                return 0
        print(f"Case not found: {args.show_case}", file=sys.stderr)
        return 1
    if args.list_cases:
        items = load_cases()["cases"]
        if args.category:
            items = [i for i in items if i["category"] == args.category]
        for c in items:
            dur = f"{c['duration_seconds']}s" if c.get("duration_seconds") else "-"
            print(f"{c['id']:42s} | {c['category']:18s} | {dur:4s} | {c['title']}")
        print(f"\nTotal: {len(items)} cases")
        return 0

    data = load_data()

    if args.render_markdown:
        paths = render_markdown_files(data)
        print(f"Rendered {len(paths)} template files:")
        for p in paths:
            print(f"  - {p.relative_to(ROOT)}")
        return 0

    if args.validate_dataset:
        seen_ids: set[str] = set()
        valid_cats = {c["slug"] for c in data["categories"]}
        total_errors = 0
        total_warnings = 0
        for item in data["templates"]:
            tid = item.get("id", "")
            if not tid or tid in seen_ids:
                print(f"[ERROR] Duplicate or missing template id: {tid!r}")
                total_errors += 1
            seen_ids.add(tid)
            if item.get("category") not in valid_cats:
                print(f"[ERROR] {tid}: unknown category {item.get('category')!r}")
                total_errors += 1
            errs, warns = lint_prompt(item.get("prompt", ""))
            for e in errs:
                print(f"[ERROR] {tid}: {e}")
                total_errors += 1
            for w in warns:
                print(f"[WARN]  {tid}: {w}")
                total_warnings += 1
        print(f"Validated {len(data['templates'])} templates: {total_errors} errors, {total_warnings} warnings.")
        return 1 if total_errors else 0

    if args.lint is not None:
        errs, warns = lint_prompt(args.lint)
        print(f"Length: {len(args.lint.strip())} / 20000 chars")
        if not errs and not warns:
            print("PASS — Prompt includes camera grammar, audio cues, and clean structure.")
            return 0
        for e in errs:
            print(f"[ERROR] {e}")
        for w in warns:
            print(f"[WARN]  {w}")
        return 1 if errs else 0

    if args.show:
        for item in data["templates"]:
            if item["id"] == args.show:
                print(f"# {item['title']} ({item['id']})")
                print(f"# Mode: {item['mode']} | Duration: {item['duration_hint']} | Aspect: {item['aspect_ratio']}\n")
                print(item["prompt"])
                return 0
        print(f"Template not found: {args.show}", file=sys.stderr)
        return 1

    if args.list or args.category:
        items = data["templates"]
        if args.category:
            items = [i for i in items if i["category"] == args.category]
        for item in items:
            print(f"{item['id']:34s} | {item['category']:15s} | {item['duration_hint']:6s} | {item['title']}")
        print(f"\nTotal: {len(items)} templates")
        return 0

    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
