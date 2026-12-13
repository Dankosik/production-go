#!/usr/bin/env python3
"""Match real vet diagnostics to the deliberate mistakes in the fixture."""

import json
import os
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory

fixture = Path(__file__).resolve().parents[1] / "lints/testdata/rejected.go"
source = fixture.read_text(encoding="utf-8")
expected = Counter(
    (name, n)
    for n, line in enumerate(source.splitlines(), 1)
    for name in re.findall(r"// want (\w+)$", line)
)
if {k[0] for k in expected} != {"copylocks", "lostcancel", "printf", "waitgroup"}:
    sys.exit("Incomplete vet fixture")
env = dict(os.environ, GOWORK="off", GOFLAGS="", GOTOOLCHAIN="local")
with TemporaryDirectory(prefix="vet-example-") as tmp:
    root = Path(tmp)
    (root / "go.mod").write_text("module example.org/rejected\n\ngo 1.25.0\n")
    (root / fixture.name).write_text(source)
    formatted = subprocess.check_output(
        ["gofmt", fixture.name], cwd=root, env=env, text=True
    )
    if formatted != source:
        sys.exit("Run gofmt on the vet fixture")
    proc = subprocess.run(
        ["go", "vet", "-json", "./..."],
        cwd=root,
        env=env,
        text=True,
        capture_output=True,
        check=False,
    )
    # Some Go releases emit the JSON on stderr with a package banner.
    data = (proc.stdout + proc.stderr).strip()
    if proc.returncode or "{" not in data:
        sys.exit(data or "No vet report")
    result = json.loads(data[data.index("{") :])
    actual = Counter()
    for name, entries in result["example.org/rejected"].items():
        for entry in entries:
            where, line, _ = entry["posn"].rsplit(":", 2)
            if Path(where).name != fixture.name:
                sys.exit(f"Unexpected file {where}")
            actual[name, int(line)] += 1
    if actual != expected:
        sys.exit(f"Missing {expected - actual}, unexpected {actual - expected}")
    print("OK: vet matched", sorted(actual))
