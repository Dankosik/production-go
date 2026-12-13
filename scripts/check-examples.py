#!/usr/bin/env python3
"""Compile, vet and execute every fenced Go example in its own package."""

import json
import os
import re
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
FENCE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")
ENV = dict(os.environ, GOWORK="off", GOTOOLCHAIN="local", GOFLAGS="")


def blocks():
    for path in sorted(ROOT.rglob("*.md")):
        if any(part.startswith(".") for part in path.relative_to(ROOT).parts):
            continue
        lines = path.read_text(encoding="utf-8").splitlines()
        fence = None
        for i, line in enumerate(lines):
            match = FENCE.match(line)
            if not match:
                continue
            marker, info = match.groups()
            if fence is None:
                fence, start = marker, i + 1
                lang = re.split(r"[ ,]", info.strip().lower())[0]
            elif marker.startswith(fence) and not info.strip():
                if lang in ("go", "golang"):
                    yield (
                        f"{path.relative_to(ROOT)}:{start + 1}",
                        "\n".join(lines[start:i]) + "\n",
                    )
                fence = None
        if fence:
            sys.exit(f"{path}:{start}: unclosed fence")


def run(*cmd):
    print("+", *cmd, flush=True)
    return subprocess.run(
        cmd, cwd=tmp, env=ENV, check=True, stdout=subprocess.PIPE, text=True
    ).stdout


with TemporaryDirectory(prefix="go-examples-") as tmp:
    root = Path(tmp)
    print(run("go", "version").strip())
    (root / "go.mod").write_text("module examples.local/skills\n\ngo 1.25.0\n")
    expected = {}
    for index, (location, source) in enumerate(blocks(), 1):
        folder = root / f"block{index}"
        folder.mkdir()
        (folder / "example_test.go").write_text(source, encoding="utf-8")
        names = re.findall(r"^func ((?:Example|Test)\w*)\(", source, re.MULTILINE)
        if not names:
            sys.exit(f"{location}: include a runnable example or test")
        print(folder.name, location, *names)
        expected.update(
            {(f"examples.local/skills/{folder.name}", n): location for n in names}
        )
    if not expected:
        sys.exit("No Go examples found")
    dirty = run("gofmt", "-l", ".")
    if dirty:
        sys.exit(f"gofmt required in {dirty}")
    run("go", "vet", "./...")
    cmd = ["go", "test", "-count=1", "-json", *sys.argv[1:], "./..."]
    print("+", *cmd, flush=True)
    result = subprocess.run(
        cmd, cwd=tmp, env=ENV, stdout=subprocess.PIPE, text=True, check=False
    )
    started, passed = set(), set()
    for line in result.stdout.splitlines():
        event = json.loads(line)
        key = event.get("Package"), event.get("Test")
        if event["Action"] == "run":
            started.add(key)
        elif event["Action"] == "pass" and key in started:
            passed.add(key)
        if result.returncode and event.get("Output"):
            print(event["Output"], end="")
    missing = expected.keys() - passed
    if result.returncode or missing:
        sys.exit(f"exit={result.returncode}, missing passes={sorted(missing)}")
    print(f"OK: {index} blocks, {len(expected)} named examples/tests passed")
