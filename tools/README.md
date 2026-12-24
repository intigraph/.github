# Forge comparison lint

Call provider methods for capabilities such as checking write access. Keep
selection by forge name inside dedicated provider packages.

From the root of a Git checkout, run offline with Git and Python 3.9+.

```sh
python3 tools/forge_lint.py
python3 -B tools/test_forge_lint.py
```

The lint reads working copies of tracked Python, JavaScript, TypeScript,
Rust, Go and shell files, including tests and extensionless shell scripts
with a shebang. It skips symlinks and submodules. Each finding prints
`path:line` and fails the command. A clean scan exits zero. Git and file
errors also fail the command.

## Adopt in another repository

Pin a local checkout of intigraph/.github at a reviewed **full commit ID**.
Record that ID in the consuming repository's tooling configuration. For
example, with a local clone and the recorded revision available offline,
run from the consuming repository root using a fresh temporary directory.

```sh
set -eu
revision=$(cat .forge-lint-revision)
test "$(git -C "$TOOLS_CLONE" rev-parse --verify "$revision^{commit}")" = "$revision"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
git -C "$TOOLS_CLONE" show "$revision:tools/forge_lint.py" > "$tmp/forge_lint.py"
python3 "$tmp/forge_lint.py" --provider-dir src/forge/providers
```

Omit the option for a caller-only repository. No directories are exempt
by default. Repeat the option only for exact, dedicated package directories.
Every file beneath each supplied directory is trusted, so keep callers and
their tests outside those directories. Review the diff before updating the pin.

This is a lexical check for literal GitHub, Forgejo and GitLab comparisons,
ignoring name case. It covers equality, inequality, eq/ne, shell tests and
simple regex matches, case labels, Rust match arms and Rust `matches!` calls.
It masks ordinary comments and strings. It cannot resolve aliases or computed
names, and complex quoting, embedded code, multiline strings and compound
patterns can cause missed or spurious findings. Review provider selection
separately.

In Rust, a forge name anywhere in a grouped, wrapped or tuple pattern counts,
and each pattern is reported once, at its first forge name. Names in the
matched expression, an arm body or a guard call do not count. The lint does
not cover `if let`, `let else`, `eq_ignore_ascii_case` or names inside a
top-level struct pattern.
