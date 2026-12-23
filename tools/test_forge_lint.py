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


if __name__ == "__main__":
    unittest.main()
