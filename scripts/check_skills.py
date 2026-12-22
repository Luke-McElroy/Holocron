#!/usr/bin/env python3
"""Check the skill inventory, basic document structure, and local links."""

import json
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit


SKILLS = frozenset({
    "git-archaeologist", "fork-in-the-road", "trust-no-one", "ducktective",
    "show-me-the-receipts", "test-drive", "you-shall-not-merge",
    "less-spaghetti", "zoom-out", "docs-without-slop", "never-again",
})
REQUIRED_SECTIONS = ("When to use", "Procedure", "Boundaries", "Result")
HEADING = re.compile(r"^ {0,3}(#{1,6})\s+(.+?)\s*#*\s*$")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
LINK = re.compile(
    r"!?\[[^\]\n]*\]\(\s*"
    r"(<[^>\n]*>|(?:\\.|[^\s()\\]|\((?:\\.|[^()\\])*\))+)"
    r"(?:\s+(?:\"[^\"]*\"|'[^']*'|\([^)]*\)))?\s*\)"
)
TEMPLATE = re.compile(r"<[^>]+>|\{[^{}]+\}")
REFERENCE_DEFINITION = re.compile(
    r"^ {0,3}\[[^\]\n]+\]:\s*(<[^>\n]+>|[^\s]+)"
    r"(?:\s+(?:\"[^\"]*\"|'[^']*'|\([^)]*\)))?\s*$"
)


def _visible_lines(text, preserve_content=False):
    """Yield lines outside fenced blocks, with inline code and comments removed."""
    fence_char = None
    fence_length = 0
    in_comment = False
    for line in text.splitlines():
        fence = FENCE.match(line)
        if fence_char:
            if (fence and fence.group(1)[0] == fence_char
                    and len(fence.group(1)) >= fence_length
                    and not fence.group(2).strip()):
                fence_char = None
            elif preserve_content and line.strip():
                yield "content in fenced block"
            continue
        if fence:
            fence_char = fence.group(1)[0]
            fence_length = len(fence.group(1))
            continue

        # Preserve only prose outside inline code and HTML comments.
        result = []
        i = 0
        while i < len(line):
            if in_comment:
                end = line.find("-->", i)
                if end == -1:
                    break
                in_comment = False
                i = end + 3
            elif line.startswith("<!--", i):
                in_comment = True
                i += 4
            elif line[i] == "`":
                end_run = i + 1
                while end_run < len(line) and line[end_run] == "`":
                    end_run += 1
                marker = line[i:end_run]
                close = line.find(marker, end_run)
                if close == -1:
                    result.append(marker)
                    i = end_run
                else:
                    if preserve_content:
                        result.append("inline code")
                    i = close + len(marker)
            else:
                result.append(line[i])
                i += 1
        yield "".join(result)


def _destinations(line):
    for match in LINK.finditer(line):
        destination = match.group(1)
        if destination.startswith("<") and destination.endswith(">"):
            destination = destination[1:-1]
        yield re.sub(r"\\([\\() <>])", r"\1", destination)


def _safe_path(root, path):
    try:
        path.resolve().relative_to(root)
        return True
    except (ValueError, OSError, RuntimeError):
        return False


def _check_links(root, source, text, errors):
    for line in _visible_lines(text):
        destinations = list(_destinations(line))
        definition = REFERENCE_DEFINITION.match(line)
        if definition:
            destination = definition.group(1)
            if destination.startswith("<") and destination.endswith(">"):
                destination = destination[1:-1]
            destinations.append(destination)
        for destination in destinations:
            if TEMPLATE.search(destination):
                continue
            try:
                parts = urlsplit(destination)
            except ValueError:
                errors.append(f"{source}: invalid link: {destination}")
                continue
            if parts.scheme.lower() in ("http", "https", "mailto"):
                continue
            if not parts.path and not parts.netloc and not parts.scheme:
                continue  # Local fragment or query.
            if parts.scheme or parts.netloc or parts.path.startswith("/"):
                errors.append(f"{source}: link is not relative: {destination}")
                continue
            target = root / source.parent / unquote(parts.path)
            if not _safe_path(root, target):
                errors.append(f"{source}: link escapes repository: {destination}")
            elif not target.exists():
                errors.append(f"{source}: broken link: {destination}")


def _frontmatter(text, source, errors):
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        errors.append(f"{source}: missing frontmatter opening delimiter")
        return {}, ""
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        errors.append(f"{source}: missing frontmatter closing delimiter")
        return {}, ""

    values = {}
    seen = set()
    for line in lines[1:end]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        match = re.fullmatch(r"([A-Za-z][\w-]*):\s*(.*?)\s*", line)
        if not match:
            errors.append(f"{source}: malformed frontmatter line: {line}")
            continue
        key, value = match.groups()
        if key in seen:
            errors.append(f"{source}: duplicate frontmatter key: {key}")
            continue
        seen.add(key)
        try:
            if value.startswith('"'):
                value = json.loads(value)
                if not isinstance(value, str):
                    raise ValueError
            elif value.startswith("'"):
                if not re.fullmatch(r"'(?:[^']|'')*'", value):
                    raise ValueError
                value = value[1:-1].replace("''", "'")
            else:
                # Block/flow YAML and nested mappings are outside the supported subset.
                if value.startswith(("|", ">", "[", "{")) or re.search(r":\s", value):
                    raise ValueError
                value = re.split(r"\s+#", value, maxsplit=1)[0]
        except (ValueError, json.JSONDecodeError):
            errors.append(f"{source}: malformed single-line value for {key}")
            continue
        values[key] = value.strip()
    return values, "\n".join(lines[end + 1:])


def _check_sections(body, source, errors):
    sections = {name: [] for name in REQUIRED_SECTIONS}
    counts = Counter()
    current = None
    for line in _visible_lines(body, preserve_content=True):
        heading = HEADING.match(line)
        if heading and len(heading.group(1)) <= 2:
            current = None
            if len(heading.group(1)) == 2 and heading.group(2) in sections:
                current = heading.group(2)
                counts[current] += 1
        elif current and not heading and line.strip():
            sections[current].append(line)
    for name in REQUIRED_SECTIONS:
        if counts[name] == 0:
            errors.append(f"{source}: missing ## {name} section")
        elif counts[name] > 1:
            errors.append(f"{source}: duplicate ## {name} section")
        if counts[name] and not sections[name]:
            errors.append(f"{source}: empty ## {name} section")


def _check_readme_table(text, errors):
    in_skills = False
    found = False
    references = []
    for line in _visible_lines(text):
        heading = HEADING.match(line)
        if heading and len(heading.group(1)) <= 2:
            if in_skills:
                break
            if len(heading.group(1)) == 2 and heading.group(2).lower() == "skills":
                in_skills = found = True
                continue
        if in_skills and "|" in line:
            for destination in _destinations(line):
                try:
                    path = urlsplit(destination).path
                except ValueError:
                    continue  # The general link check reports the malformed URL.
                if re.fullmatch(r"skills/.+/SKILL\.md", path):
                    references.append(path)
    if not found:
        errors.append("README.md: missing ## Skills section")
        return
    expected = {f"skills/{name}/SKILL.md" for name in SKILLS}
    counts = Counter(references)
    for path in sorted(expected):
        if counts[path] != 1:
            errors.append(f"README.md: skills table must reference {path} once (found {counts[path]})")
    for path in sorted(counts.keys() - expected):
        errors.append(f"README.md: unexpected skills table reference: {path}")


def _check_supporting_markdown(root, errors):
    """Check Markdown under docs and skills without revisiting skill files."""
    skill_files = {Path("skills") / name / "SKILL.md" for name in SKILLS}

    def visit(source, ancestors):
        path = root / source
        if source in skill_files:
            return  # These files are checked separately, including path safety.
        if source.suffix.lower() != ".md" and not path.is_dir():
            return
        if not _safe_path(root, path):
            errors.append(f"{source}: path escapes repository")
            return
        if path.is_dir():
            resolved = path.resolve()
            if resolved in ancestors:
                errors.append(f"{source}: directory symlink cycle")
                return
            try:
                children = sorted(path.iterdir())
            except OSError as exc:
                errors.append(f"{source}: cannot read directory: {exc}")
                return
            for child in children:
                visit(source / child.name, ancestors | {resolved})
        elif source.suffix.lower() == ".md":
            try:
                text = path.read_text(encoding="utf-8")
            except (OSError, UnicodeError) as exc:
                errors.append(f"{source}: cannot read file: {exc}")
                return
            _check_links(root, source, text, errors)

    for directory in ("docs", "skills"):
        if (root / directory).exists() or (root / directory).is_symlink():
            visit(Path(directory), set())


def validate(root):
    """Return a list of errors for the repository at *root*."""
    root = Path(root).resolve()
    errors = []
    skills_dir = root / "skills"
    if not skills_dir.is_dir() or not _safe_path(root, skills_dir):
        errors.append("skills: missing or unsafe directory")
        entries = {}
    else:
        try:
            entries = {entry.name: entry for entry in skills_dir.iterdir() if entry.is_dir()}
        except OSError as exc:
            errors.append(f"skills: cannot read directory: {exc}")
            entries = {}
    for name in sorted(SKILLS - entries.keys()):
        errors.append(f"skills/{name}: missing skill directory")
    for name in sorted(entries.keys() - SKILLS):
        errors.append(f"skills/{name}: unexpected skill directory")
    for name in sorted(SKILLS & entries.keys()):
        source = Path("skills") / name / "SKILL.md"
        path = root / source
        if not _safe_path(root, path):
            errors.append(f"{source}: path escapes repository")
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            errors.append(f"{source}: cannot read file: {exc}")
            continue
        if not text.strip():
            errors.append(f"{source}: empty file")
            continue
        values, body = _frontmatter(text, source, errors)
        if values.get("name") != name:
            errors.append(f"{source}: name must be {name}")
        if not values.get("description"):
            errors.append(f"{source}: description must be nonempty")
        _check_sections(body, source, errors)
        _check_links(root, source, body, errors)

    readme = Path("README.md")
    if not _safe_path(root, root / readme):
        errors.append("README.md: path escapes repository")
    else:
        try:
            text = (root / readme).read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            errors.append(f"README.md: cannot read file: {exc}")
        else:
            _check_readme_table(text, errors)
            _check_links(root, readme, text, errors)
    _check_supporting_markdown(root, errors)
    return errors


def main(argv=None):
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", type=Path, default=Path(__file__).resolve().parent.parent)
    args = parser.parse_args(argv)
    errors = validate(args.root)
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    print("Skill checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
