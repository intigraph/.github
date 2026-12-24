import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from forge_lint import findings


class ForgeLintTest(unittest.TestCase):
    def test_comparisons(self):
        for suffix, snippet in [
            (".py", "if req.forge == 'ForgeJo':"),
            (".py", 'if "GITHUB" != name:'),
            (".js", "if (name !== 'gitlab') {}"),
            (".ts", 'if ("GitHub" === name) {}'),
            (".tsx", "case 'forgejo':"),
            (".rs", 'if "gitlab" == name {}'),
            (".rs", '"GitHub" => run(),'),
            (".go", 'if name != "GitLab" {}'),
            (".go", 'case "GitHub":'),
            (".sh", '[ "$forge" = github ]'),
            (".bash", "[[ 'FORGEJO' != $name ]]"),
            (".sh", '[[ "$name" =~ ^gitlab$ ]]'),
            (".sh", 'case "$name" in github|other) exit 1 ;; esac'),
            (".sh", '  "GitLab") echo ok ;;'),
            (".sh", "test $name -eq 'GitHub'"),
            (".js", "name eq 'github'"),
        ]:
            with self.subTest(snippet=snippet):
                self.assertEqual(list(findings("\n" + snippet, suffix)), [2])

    def test_non_comparisons(self):
        for suffix, snippet in [
            (".py", 'provider = "github"'),
            (".py", 'if provider.can_write():  # name == "GitHub"'),
            (".py", '''example = 'name == "Forgejo"' '''),
            (".sh", 'forge="github" # "$forge" = gitlab'),
            (".sh", '[ "$host" = github.com ]'),
            (".ts", '/* name === "GitLab" */ // name != "github"'),
            (".rs", 'name == "github-enterprise"'),
            (".go", 'fmt.Println("Forgejo")'),
        ]:
            with self.subTest(snippet=snippet):
                self.assertEqual(list(findings(snippet, suffix)), [])

    def test_rust_patterns(self):
        # Each fixture has one selection, starting on line 2.
        for snippet in [
            '"forgejo" | "gitea" => Kind::Forgejo,',
            '"gitea" | "forgejo" => Kind::Forgejo,',
            '"GitHub" | "gitlab" => run(),',
            '"github"\n    | "forgejo"\n    | "gitlab" => run(),',
            '| "github" | "other" => run(),',
            '"github" | "other" if enabled => run(),',
            'Some("github" | "other") => run(),',
            'None | Some("github") => run(),',
            '("read", "github") | ("write", _) => run(),',
            'name @ ("other" | "gitlab") => run(name),',
            'r#"github"# | r"other" => run(),',
            'b"github" | b"other" => run(),',
            'matches!(to, Some("github"))',
            'matches!(name, "github" | "forgejo")',
            'matches!(name, "other" | "GitLab",)',
            'matches! [name, "github" if enabled]',
            'matches!(pick(a, (b, c)), Ok("forgejo"))',
            "matches!(cast::<&'a str>(&'b name), \"github\")",
            "matches!(name.split('(').next(), Some(\"github\"))",
        ]:
            for source in [snippet, "match name {" + snippet + "}"]:
                with self.subTest(source=source):
                    self.assertEqual(list(findings("\n" + source, ".rs")), [2])

    def test_rust_grouped_selector(self):
        source = """
match kind.to_lowercase().as_str() {
    "github" => Kind::GitHub,
    "gitlab" => { Kind::GitLab }
    "forgejo" | "gitea" => Kind::Forgejo,
    "bitbucket" => Kind::Bitbucket,
    _ => detect(host),
}
pub fn is_target(to: Option<&str>) -> bool {
    matches!(to, Some("github"))
}
"""
        self.assertEqual(list(findings(source, ".rs")), [3, 4, 5, 10])

    def test_rust_non_patterns(self):
        for snippet in [
            'match kind { Kind::A | Kind::B => "github", _ => "gitlab" }',
            'match kind { Kind::A => { "github" } Kind::B | Kind::C => run() }',
            'match kind { Kind::A => find("github"), Kind::B => run() }',
            'match find("github") { Ok(_) => run(), Err(_) => stop() }',
            'match name { name if allowed(name, "github") => run(), _ => stop() }',
            'match name { "github-enterprise" | "github.com" => run(), _ => stop() }',
            'match kind { #[cfg(feature = "github")] Kind::A | Kind::B => run() }',
            'matches!(find(name, "github"), Ok(_))',
            'matches!(kind, Kind::A | Kind::B) && enabled("github")',
            'matches!(name, name if allowed(name, "github"))',
            'matches!(name, "github-enterprise" | "other")',
            'matches!(provider.kind(), Kind::GitHub | Kind::Forgejo)',
            'let names = kinds.map(|_| "github");',
            'let provider = Some("github");',
            '// "github" | "gitlab" => run()',
            '/* matches!(name, "github") */',
            'let example = r#"\nmatch name { "github" | "gitlab" => run() }\n"#;',
            'let example = "\nmatches!(name, \\"github\\")\n";',
        ]:
            with self.subTest(snippet=snippet):
                self.assertEqual(list(findings(snippet, ".rs")), [])

    def test_own_sources(self):
        for path in [Path(__file__), Path(__file__).with_name("forge_lint.py")]:
            with self.subTest(path=path):
                self.assertEqual(list(findings(path.read_text(), ".py")), [])

    def test_repository(self):
        script = Path(__file__).with_name("forge_lint.py").resolve()
        with tempfile.TemporaryDirectory(dir=".") as tmp:
            root = Path(tmp)
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            for path in ["src/forge/providers/api.py", "src/forge/providers_extra/api.py",
                         "tests/providers/test_api.py", "bin/check"]:
                file = root / path
                file.parent.mkdir(parents=True)
                file.write_text('#!/bin/sh\nname == "gitlab"\n')
            subprocess.run(["git", "add", "."], cwd=root, check=True)

            def run(directory):
                return subprocess.run(
                    [sys.executable, script, "--provider-dir", directory],
                    cwd=root, capture_output=True, text=True,
                )

            result = run("src/forge/providers")
            self.assertEqual(result.returncode, 1, result.stderr)
            self.assertEqual([row.split(": ")[0] for row in result.stdout.splitlines()],
                             ["bin/check:2", "src/forge/providers_extra/api.py:2",
                              "tests/providers/test_api.py:2"])
            for invalid in [".", "..", "/"]:
                self.assertEqual(run(invalid).returncode, 2)
            for caller in ["bin/check", "tests/providers/test_api.py",
                           "src/forge/providers_extra/api.py"]:
                (root / caller).write_text("")
            self.assertEqual(run("src/forge/providers").returncode, 0)

    def test_rust_provider_boundary(self):
        script = Path(__file__).with_name("forge_lint.py").resolve()
        source = 'match name {\n    "forgejo" | "gitea" => run(),\n}\n' \
                 'matches!(name, Some("github"));\n'
        provider, sibling, caller = [
            "src/forge/providers/mod.rs", "src/forge/providers.rs", "src/webhook.rs"]
        with tempfile.TemporaryDirectory(dir=".") as tmp:
            root = Path(tmp)
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            for path in [provider, sibling, caller]:
                (root / path).parent.mkdir(parents=True, exist_ok=True)
                (root / path).write_text(source)
            subprocess.run(["git", "add", "."], cwd=root, check=True)

            def run(*args):
                result = subprocess.run([sys.executable, script, *args], cwd=root,
                                        capture_output=True, text=True)
                return result.returncode, [
                    row.split(": ")[0] for row in result.stdout.splitlines()]

            exempt = ["--provider-dir", "src/forge/providers"]
            callers = [f"{sibling}:2", f"{sibling}:4", f"{caller}:2", f"{caller}:4"]
            self.assertEqual(run(*exempt), (1, callers))
            self.assertEqual(run(), (1, callers[:2] + [f"{provider}:2", f"{provider}:4"]
                                     + callers[2:]))
            for path in [sibling, caller]:
                (root / path).write_text("provider.run();\n")
            self.assertEqual(run(*exempt), (0, []))


if __name__ == "__main__":
    unittest.main()
