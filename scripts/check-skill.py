#!/usr/bin/env python3
"""Verify skills frontmatter, invocation sync, local link graph, and manifests."""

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


def skill_dir_for(path):
    if not path.is_relative_to(skills):
        return None
    rel = path.relative_to(skills)
    return skills / rel.parts[0] if rel.parts else None


def links(path):
    targets = set()
    in_code = False
    owner_skill = skill_dir_for(path)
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
            boundary = owner_skill if owner_skill else root
            if not dest.is_relative_to(boundary):
                failures.append(
                    f"{label} (cross-skill link forbidden; call the Skill tool instead)"
                    if owner_skill
                    else label
                )
                continue
            if not dest.exists():
                failures.append(label)
                continue
            if anchor and dest.is_file():
                headings = re.findall(r"^#+ +(.+)$", read(dest), re.MULTILINE)
                ids = [
                    re.sub(r"[^\w\s-]", "", h.lower()).replace(" ", "-")
                    for h in headings
                ]
                require(anchor in ids, f"{label} (missing anchor #{anchor})")
            targets.add(dest)
    require(not in_code, f"{path} unclosed fence")
    return targets


def parse_frontmatter(path):
    text = read(path)
    match = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.DOTALL)
    if not match:
        failures.append(f"{path.relative_to(root)}: malformed frontmatter or missing body")
        return None, ""
    raw_fm, body = match.groups()
    data = {}
    lines = raw_fm.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        key_match = re.match(r"^([a-z0-9-]+):(?:\s*(.*))?$", line)
        if not key_match:
            failures.append(f"{path.relative_to(root)}: invalid frontmatter line: {line}")
            return None, body
        key, val = key_match.groups()
        val = (val or "").strip()
        if key in data:
            failures.append(f"{path.relative_to(root)}: duplicate key `{key}`")
            return None, body
        if val == ">-":
            folded = []
            i += 1
            while i < len(lines) and lines[i].startswith("  "):
                folded.append(lines[i][2:].strip())
                i += 1
            if not folded:
                failures.append(f"{path.relative_to(root)}: empty folded value for `{key}`")
                return None, body
            data[key] = " ".join(folded)
            continue
        if ": " in val and not (
            (val.startswith('"') and val.endswith('"'))
            or (val.startswith("'") and val.endswith("'"))
        ):
            failures.append(f"{path.relative_to(root)}: unquoted `: ` in `{key}`")
        data[key] = val.strip('"').strip("'")
        i += 1
    return data, body


def parse_openai_yaml(path):
    if not path.is_file():
        failures.append(f"Missing {path.relative_to(root)}")
        return {}
    sections = {}
    current = None
    for line_no, line in enumerate(read(path).splitlines(), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        sec = re.match(r"^([a-z_]+):$", line)
        if sec:
            current = sec.group(1)
            sections.setdefault(current, {})
            continue
        kv = re.match(r"^  ([a-z_]+):\s*(.+)$", line)
        if kv and current is not None:
            k, v = kv.groups()
            sections[current][k] = v.strip().strip('"').strip("'")
            continue
        failures.append(f"{path.relative_to(root)}:{line_no}: unexpected line `{line}`")
    return sections


documents = {
    p
    for p in root.rglob("*.md")
    if not any(x.startswith(".") for x in p.relative_to(root).parts)
}
graph = {path: links(path) for path in documents}
entries = {path / "SKILL.md" for path in skills.iterdir() if path.is_dir()}
require(len(entries) == 12, f"Expected 12 documented skills, found {len(entries)}")

allowed_keys = {"name", "description", "license", "disable-model-invocation"}
for entry in sorted(entries):
    require(entry in graph[root / "README.md"], f"Missing README entry {entry}")
    name = entry.parent.name
    require(
        re.fullmatch(r"go-[a-z0-9]+(?:-[a-z0-9]+)*", name) and len(name) <= 64,
        f"Invalid skill folder name {name}",
    )
    fm, body = parse_frontmatter(entry)
    if fm is None:
        continue
    unknown = set(fm) - allowed_keys
    require(not unknown, f"{name}: unknown frontmatter keys {sorted(unknown)}")
    require(fm.get("name") == name, f"{name}: frontmatter name mismatch")
    require(fm.get("license") == license_id, f"{name}: invalid license")
    desc = fm.get("description", "")
    require(0 < len(desc) <= 1024, f"{name}: invalid description length")
    require(len(body.splitlines()) <= 500 and body.strip(), f"{name}: invalid body")

    user_invoked = fm.get("disable-model-invocation") == "true"
    if "disable-model-invocation" in fm:
        require(
            fm["disable-model-invocation"] in ("true", "false"),
            f"{name}: disable-model-invocation must be boolean",
        )

    openai = parse_openai_yaml(entry.parent / "agents" / "openai.yaml")
    iface = openai.get("interface", {})
    require(bool(iface.get("display_name")), f"{name}: missing openai.yaml display_name")
    require(
        bool(iface.get("short_description")),
        f"{name}: missing openai.yaml short_description",
    )
    allow_implicit_false = (
        openai.get("policy", {}).get("allow_implicit_invocation") == "false"
    )
    require(
        user_invoked == allow_implicit_false,
        f"{name}: SKILL.md disable-model-invocation and agents/openai.yaml policy out of sync",
    )

    seen, stack = set(), [entry]
    while stack:
        path = stack.pop()
        if path in seen or not path.is_relative_to(entry.parent):
            continue
        seen.add(path)
        stack.extend(graph.get(path, ()))
    for ref in entry.parent.rglob("*.md"):
        require(ref in seen, f"Unreachable {ref.relative_to(root)}")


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
    f"OK: {len(entries)} skills, {len(graph)} Markdown files, invocation sync, local links, role reachability, 4 manifests"
)
