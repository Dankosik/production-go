# Local effects (TOCTOU, archives, bombs & exec)

- **Rooted filesystem access**: for untrusted paths on supported Go versions, use [`os.Root`](https://go.dev/blog/osroot) rather than checking a path before opening it (path-then-open is vulnerable to TOCTOU).
- **Archive extraction (zip-slip)**: enforce an allowlisted relative path policy rejecting absolute paths, `..` traversal, symlinks/hardlinks, special files, and mount-boundary escapes.
- **Resource bounds (decompression bombs)**: bound compressed input size, expanded bytes, archive nesting depth, entry count, concurrent workers, and residual work.
- **Subprocess option injection**: use a trusted executable path and insert `--` before untrusted positional arguments where supported so leading `-` values cannot be parsed as flags.
