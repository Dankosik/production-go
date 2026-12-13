#!/usr/bin/env python3
"""Verify this collection's frontmatter subset, local link graph and manifests."""

import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

root = Path(__file__).resolve().parents[1]
skills = root / "skills"
license_id = "MIT OR Apache-2.0"
failures = []


def require(condition, message):
    if not condition:
        failures.append(str(message))


def read(path):
    return path.read_text(encoding="utf-8")


def links(path):
    targets = set()
    in_code = False
    for line_no, line in enumerate(read(path).splitlines(), 1):
        if line.lstrip().startswith(("```", "~~~")):
            in_code = not in_code
            continue
        if in_code:
            continue
        for link in re.findall(r"\[[^\]]*\]\(([^)]+)\)", line):
            if link.startswith("https://"):
                continue
            part, _, anchor = link.partition("#")
            dest = (path.parent / part).resolve() if part else path
            label = f"{path.relative_to(root)}:{line_no} {link}"
            boundary = skills if path.is_relative_to(skills) else root
            if not dest.is_relative_to(boundary) or not dest.exists():
                failures.append(label)
                continue
            if anchor and dest.is_file():
                headings = re.findall(r"^#+ +(.+)$", read(dest), re.MULTILINE)
                ids = [
                    re.sub(r"[^\w\s-]", "", h.lower()).replace(" ", "-")
                    for h in headings
                ]
                require(anchor in ids, label)
            targets.add(dest)
    require(not in_code, f"{path} unclosed fence")
    return targets


documents = {
    p
    for p in root.rglob("*.md")
    if not any(x.startswith(".") for x in p.relative_to(root).parts)
}
graph = {path: links(path) for path in documents}
entries = {path / "SKILL.md" for path in skills.iterdir() if path.is_dir()}
require(len(entries) == 11, "Expected the eleven documented skills")
for entry in sorted(entries):
    require(entry in graph[root / "README.md"], f"Missing README entry {entry}")
    name = entry.parent.name
    require(
        re.fullmatch(r"go-[a-z0-9]+(?:-[a-z0-9]+)*", name) and len(name) <= 64, name
    )
    header = re.fullmatch(
        r"---\nname: ([a-z0-9-]+)\ndescription: >-\n((?:  [^\n]+\n)+)"
        r"license: MIT OR Apache-2\.0\n---\n(.+)",
        read(entry),
        re.DOTALL,
    )
    if not header:
        failures.append(f"{name} malformed frontmatter or missing body")
        continue
    declared, description, body = header.groups()
    require(declared == name and 0 < len(description.strip()) <= 1024, name)
    require(len(body.splitlines()) <= 500 and body.strip(), name)
    # Reach role briefs through the coordinator without exposing them to implementers.
    seen, stack = set(), [entry]
    while stack:
        path = stack.pop()
        if path in seen or not path.is_relative_to(entry.parent):
            continue
        seen.add(path)
        stack.extend(graph.get(path, ()))
    for ref in entry.parent.rglob("*.md"):
        require(ref in seen, f"Unreachable {ref}")


def manifest(path):
    return json.loads(read(root / path))


portable = manifest("plugin.json")
claude = manifest(".claude-plugin/plugin.json")
cm = manifest(".claude-plugin/marketplace.json")
am = manifest(".agents/plugins/marketplace.json")
require(
    portable["$schema"] == "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
    "schema",
)
for item in [portable, claude, cm, am, *cm["plugins"], *am["plugins"]]:
    require(item["name"] == "production-go", "name mismatch")
require(len(cm["plugins"]) == len(am["plugins"]) == 1, "marketplace count")
require(cm["plugins"][0]["source"] == "./", "Claude source")
require(am["plugins"][0]["source"] == {"source": "local", "path": "./"}, "local source")
for key in ("name", "license", "description", "version", "keywords", "author"):
    require(claude[key] == portable[key], key)
require(
    claude["license"] == license_id and cm["owner"] == claude["author"], "license/owner"
)
require(re.fullmatch(r"\d+\.\d+\.\d+", portable["version"]), "version")
interface = portable["extensions"]["com.openai"]["interface"]
require(
    interface["displayName"] == am["interface"]["displayName"] == "Production Go",
    "display name",
)
for key, limit in {
    "displayName": 30,
    "shortDescription": 30,
    "longDescription": 4000,
    "developerName": 80,
    "category": 80,
}.items():
    require(0 < len(interface[key]) <= limit, key)
require(
    len(interface["defaultPrompt"]) <= 3
    and all(0 < len(s) <= 128 for s in interface["defaultPrompt"]),
    "prompts",
)
for key in ("composerIcon", "logo"):
    icon = (root / interface[key]).resolve()
    require(
        icon.is_relative_to(root) and ET.parse(icon).getroot().tag.endswith("svg"), key
    )
if failures:
    sys.exit("\n".join(failures))
print(
    f"OK: {len(entries)} skills, {len(graph)} Markdown files, local links, role reachability, 4 manifests"
)
