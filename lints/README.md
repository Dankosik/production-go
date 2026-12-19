# Native Go checks and mutation exercise

Use gofmt, explicit `go vet ./...` and the repository's configured checks directly. go test invokes a subset of vet. [The rejected fixture](testdata/rejected.go) deliberately discards a cancel function, passes a lock by value, formats the wrong type and registers a WaitGroup inside its goroutine. [The verifier](../scripts/check-lints.py) uses a temporary module and matches each JSON diagnostic to its analyzer and line. It rejects unexpected findings. The fixture stays outside package discovery. No special lint configuration belongs in the target project.

## See an equality mutation survive

Use Git with a local identity and [Gremlins v0.6.0](https://github.com/go-gremlins/gremlins/releases/tag/v0.6.0). The optional installation below writes the binary to a temporary directory and uses the normal Go download cache. Use an approved module source. Start at the distribution root in a disposable shell.

```sh
set -eu
src="$PWD/examples/cut"
tmp=$(mktemp -d)
mkdir "$tmp/bin" "$tmp/module"
GOBIN="$tmp/bin" go install github.com/go-gremlins/gremlins/cmd/gremlins@v0.6.0
cd "$tmp/module"
export GOWORK=off
git init -q -b exercise
cp "$src/go.mod" "$src/quota_test.go" .
sed 's/n <= 8/n < 8/' "$src/quota.go" > quota.go
git add go.mod quota.go quota_test.go
git commit -qm base
base=$(git rev-parse HEAD)
cp "$src/quota.go" .
git diff
git add quota.go
git commit -qm inclusive
go test -count=1 -v .
"$tmp/bin/gremlins" unleash --diff "$base" --workers 1 --output "$tmp/weak.json" .
cp "$src/equal_test.go" .
git add equal_test.go
git commit -qm equality
go test -count=1 -v .
"$tmp/bin/gremlins" unleash --diff "$base" --workers 1 --output "$tmp/strong.json" .
```

[Inside and outside](../examples/cut/quota_test.go) alone let the boundary mutant live. [Equality](../examples/cut/equal_test.go) kills it. Check the two operator locations in each report. The unchanged Positive control should be skipped. The exit status and percentage cannot substitute for that comparison. Preserve the reports before retiring your temporary directory.

## When no operator matches

In a scratch copy of [records](../examples/records/records.go), run `go test -count=1 -v ./...`. Replace `bytes.Clone(scan.Bytes())` with `scan.Bytes()` and remove the unused bytes import. Rerun unchanged tests. Look for a content failure in TestReadKeepsFirstLineAcrossRefill while TestSingle passes. This is a manual targeted mutation. A build error gives no evidence of detection. In the observed diff run Gremlins produced no results for this repair.

For real changes follow [mutation evidence and triage](../skills/go-testing/references/mutation.md#diff-mutations).
