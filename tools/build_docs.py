#!/usr/bin/env python3
"""Stage the root ``PART*_{cn,en}.md`` notes into ``docs/`` for the MkDocs build.

The repository keeps its notes at the repository root (``PART1_en.md`` …
``PART4_cn.md``) so that GitHub renders them directly.  MkDocs needs a single
``docs_dir``; this script copies each unit into ``docs/cn/unitNN.md`` /
``docs/en/unitNN.md``, removes the repeated promo header bullets, and adds
front matter (``title`` + ``description``) so every page has a distinct
<title> and meta description for search engines.  It also copies ``figures/``
next to the staged pages so relative image links keep working.

Run from the repository root:

    python tools/build_docs.py
"""

from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
FIGURES = ROOT / "figures"

# "# 📐 UNIT 1: Polynomial and Rational Functions" / "# 📦 UNIT 4: ..."
UNIT_RE = re.compile(r"^#\s+.*?UNIT\s+(?P<number>\d+)\s*[:：]\s*(?P<title>.+?)\s*$")
HEADING_RE = re.compile(r"^(?P<hashes>#{1,6})\s+(?P<text>.*)$")
SOURCE_RE = re.compile(r"^PART(?P<number>\d+)_(?P<language>cn|en)\.md$")

CN_NAMES = {
    1: "多项式与有理函数",
    2: "指数与对数函数",
    3: "三角函数与极坐标",
    4: "参数、向量与矩阵",
}

PROMO_PREFIXES = (
    "- 这份笔记由",
    "- 我的其他课程笔记",
    "- This note is maintained",
)

MAX_DESCRIPTION = 160

_MD_NOISE = re.compile(r"[*_`>#\[\]]")
_INLINE_MATH = re.compile(r"\$\$?.+?\$\$?", re.DOTALL)
_HTML_TAG = re.compile(r"<[^>]+>")


def _clean_inline(text: str) -> str:
    """Turn a Markdown paragraph into a plain-text meta description."""
    text = _HTML_TAG.sub("", text)
    text = _INLINE_MATH.sub("", text)
    text = _MD_NOISE.sub("", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def _first_paragraph(lines: list[str]) -> str:
    """Return the first ordinary paragraph after the unit heading."""
    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith(("#", "|", "-", ">", "---", "```", "$$", "![", "<")):
            continue
        cleaned = _clean_inline(stripped)
        if len(cleaned) >= 20:
            return cleaned[:MAX_DESCRIPTION].rstrip()
    return ""


def parse_unit(path: Path) -> tuple[int, str, str, str]:
    """Return ``(unit_number, title, description, body)`` for one source file."""
    lines = path.read_text(encoding="utf-8").splitlines()
    for index, line in enumerate(lines):
        match = UNIT_RE.match(line)
        if not match:
            continue
        number = int(match.group("number"))
        title = match.group("title").strip()
        raw_body = lines[index + 1:]
        description = _first_paragraph(raw_body)
        # Drop the repeated promo bullets; keep everything else verbatim.
        body_lines = [
            line for line in raw_body
            if not line.lstrip().startswith(PROMO_PREFIXES)
        ]
        body = "\n".join(body_lines).strip() + "\n"
        return number, title, description, body
    raise SystemExit(f"ERROR: no UNIT heading found in {path.name}")


def _front_matter(title: str, description: str) -> str:
    escaped_title = title.replace("\\", "\\\\").replace('"', '\\"')
    escaped_description = description.replace("\\", "\\\\").replace('"', '\\"')
    return (
        "---\n"
        f'title: "{escaped_title}"\n'
        f'description: "{escaped_description}"\n'
        "---\n\n"
    )


def stage(language: str) -> list[tuple[int, str]]:
    pages: list[tuple[int, str]] = []
    seen: dict[int, str] = {}
    sources = sorted(
        (p for p in ROOT.iterdir() if (m := SOURCE_RE.match(p.name)) and m.group("language") == language),
        key=lambda p: int(SOURCE_RE.match(p.name).group("number")),  # type: ignore[union-attr]
    )
    for source in sources:
        number, title, description, body = parse_unit(source)
        expected = int(SOURCE_RE.match(source.name).group("number"))  # type: ignore[union-attr]
        if number != expected:
            raise SystemExit(
                f"ERROR: {source.name} declares UNIT {number} but its filename says PART{expected}; "
                "fix the heading or the filename."
            )
        if number in seen:
            raise SystemExit(
                f"ERROR: unit number collision - '{source.name}' and '{seen[number]}' both "
                f"declare Unit {number}; one page would silently overwrite the other."
            )
        seen[number] = source.name

        if language == "cn":
            chinese_name = CN_NAMES.get(number, title)
            display_title = f"第 {number} 单元：{chinese_name}"
            page_heading = f"# 第 {number} 单元：{chinese_name}（{title}）\n\n"
            if not description:
                description = f"AP Precalculus 笔记 — {display_title}"
        else:
            display_title = f"Unit {number}: {title}"
            page_heading = f"# {display_title}\n\n"
            if not description:
                description = f"AP Precalculus notes — {display_title}"

        target = DOCS / language / f"unit{number:02d}.md"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(_front_matter(display_title, description) + page_heading + body, encoding="utf-8")
        pages.append((number, display_title))
        print(f"  staged {source.name} -> {target.relative_to(ROOT)}")
    return pages


def copy_figures(language: str) -> None:
    if FIGURES.is_dir():
        shutil.copytree(FIGURES, DOCS / language / "figures", dirs_exist_ok=True)


def main() -> int:
    for generated in (DOCS / "cn", DOCS / "en"):
        if generated.exists():
            shutil.rmtree(generated)

    print("Staging Chinese units:")
    cn_pages = stage("cn")
    copy_figures("cn")
    print("Staging English units:")
    en_pages = stage("en")
    copy_figures("en")

    expected = list(range(1, 5))
    for language, pages in (("cn", cn_pages), ("en", en_pages)):
        numbers = sorted(number for number, _ in pages)
        if numbers != expected:
            print(f"WARNING: {language} units are {numbers}, expected 1..4", file=sys.stderr)

    print(f"Done: {len(cn_pages)} Chinese + {len(en_pages)} English pages in docs/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
