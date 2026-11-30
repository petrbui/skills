#!/usr/bin/env python3
"""Validate every skill under skills/. Exits non-zero on the first broken rule set."""
import json
import pathlib
import re
import sys

MAX_SKILL_CHARS = 20_000  # Claude Code re-attaches only this much of a skill after compaction
MAX_DESCRIPTION_CHARS = 1024

errors = []
for skill_md in sorted(pathlib.Path("skills").glob("*/SKILL.md")):
    folder = skill_md.parent
    text = skill_md.read_text(encoding="utf-8")
    fail = lambda msg: errors.append(f"{skill_md}: {msg}")

    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not match:
        fail("missing YAML frontmatter")
        continue
    meta = dict(line.split(": ", 1) for line in match.group(1).splitlines() if ": " in line)

    if meta.get("name") != folder.name:
        fail(f"name '{meta.get('name')}' must equal folder name '{folder.name}'")
    if not 0 < len(meta.get("description", "")) <= MAX_DESCRIPTION_CHARS:
        fail(f"description must be 1-{MAX_DESCRIPTION_CHARS} chars")
    if len(text) > MAX_SKILL_CHARS:
        fail(f"{len(text)} chars, limit is {MAX_SKILL_CHARS}")

    for ref in sorted(set(re.findall(r"`(references/[^`]+)`", text))):
        if not (folder / ref).is_file():
            fail(f"links to missing file {ref}")

    changelog = folder / "CHANGELOG.md"
    if changelog.is_file() and "version" in meta:
        top = re.search(r"^## \[([^\]]+)\]", changelog.read_text(encoding="utf-8"), re.M)
        if not top or top.group(1) != meta["version"]:
            fail(f"version {meta['version']} != newest CHANGELOG entry {top.group(1) if top else None}")

plugin_json = pathlib.Path(".claude-plugin/plugin.json")
if plugin_json.is_file():
    plugin = json.loads(plugin_json.read_text(encoding="utf-8"))
    skill_md = pathlib.Path("skills") / plugin["name"] / "SKILL.md"
    if skill_md.is_file() and f"\nversion: {plugin.get('version')}\n" not in skill_md.read_text(encoding="utf-8"):
        errors.append(f"{plugin_json}: version {plugin.get('version')} != version in {skill_md}")

print("\n".join(errors) or "all skills valid")
sys.exit(1 if errors else 0)
