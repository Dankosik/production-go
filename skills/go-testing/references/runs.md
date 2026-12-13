# Did the intended case finish?

Run `go test -count=1 -json ./pkg >run.json` with the real package, flags and tags. Keep stderr and the command status separately. Store evidence outside the tree. Read the raw [events](https://pkg.go.dev/cmd/test2json) even on failure. A successful package event can mean no matching tests.

```sh
jq -r 'select(.Test and (.Action == "run" or .Action == "pass" or .Action == "fail" or .Action == "skip")) | [.Package, .Test, .Action] | @tsv' run.json
```

For every expected package and full test or subtest name, match run to terminal pass or fail. Count distinct executed cases per package. List skips, missing names, incomplete events and build failures separately. A passing parent cannot stand in for a skipped child. A missing expected test never passes. Check the process status and package outcome too.

For one required case in an uncached single run, this check fails on missing, skipped or repeated events. Set pkg and name to the import path and exact full name, including subtest suffix.

```sh
jq -es --arg pkg "${pkg:?set the import path}" --arg name "${name:?set the test name}" '
  [.[] | select(.Package == $pkg and .Test == $name)
   | .Action | select(. == "run" or . == "pass" or . == "fail" or . == "skip")]
  == ["run", "pass"]' run.json
```

For a freeze, preserve sorted package-qualified inventories before and after. Include discovered top-level tests, examples, fuzz targets and benchmarks from `go test -list .` per package, and actual named events with outcomes from identical uncached runs. Listing omits dynamic subtests. Benchmarks and fuzz campaigns need their own executions when claimed. Preserve tags, platform, module, TestMain, fixtures, seeds and any required integration configuration. Investigate differences before accepting evidence.
