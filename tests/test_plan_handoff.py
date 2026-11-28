"""Exercise the manual install and the plan format documented for agents."""

import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class PlanHandoffTest(unittest.TestCase):
    def test_documented_install_runs_the_plan(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            install = root / "agent skills"
            group = re.search(r'^cp -R skills/\{([^}]+)\}', (ROOT / "README.md").read_text(), re.M)
            self.assertIsNotNone(group, "Expected the documented set of plan workflow folders")
            for name in group[1].split(","):
                shutil.copytree(ROOT / "skills" / name, install / name)

            planner = (install / "writing-plans/SKILL.md").read_text()
            template = re.search(r'`(#+ Task N: <title>)`', planner)
            self.assertIsNotNone(template, "The planner must specify an executable task heading")
            repo = root / "worktree"
            repo.mkdir()

            def run(*args):
                return subprocess.check_output(args, cwd=repo, text=True).strip()

            def commit(message):
                run("git", "-c", "user.name=Test", "-c", "user.email=test@example.org",
                    "commit", "-qm", message)

            run("git", "init", "-q")
            plan = repo / "plan.md"
            tasks = []
            for number, title in enumerate(["First edit", "Second edit"], start=1):
                heading = template[1].replace("N", str(number)).replace("<title>", title)
                tasks.append(f"{heading}\n- [ ] {title}\n")
            plan.write_text("\n".join(tasks))
            run("git", "add", "plan.md")
            commit("Add plan")

            executor = install / "executing-plans/scripts"
            start = run(executor / "task-start", plan, "1")
            fields = dict(line.split(": ", 1) for line in start.splitlines())
            self.assertEqual(Path(fields["brief"]).read_text().strip(), tasks[0].strip())
            self.assertEqual(fields["base"], run("git", "rev-parse", "HEAD"))

            (repo / "result").write_text("first edit\n")
            run("git", "add", "result")
            commit("Complete first edit")
            done = run(executor / "task-done", plan, "1", fields["base"], "--", "test", "-s", "result")
            self.assertIn("Task 1: complete", done)

            package = repo / "review.diff"
            run(install / "subagent-driven-development/scripts/review-package",
                plan, fields["base"], "HEAD", package)
            self.assertIn("+first edit", package.read_text())
            self.assertTrue((install / "requesting-code-review/code-reviewer.md").is_file())


if __name__ == "__main__":
    unittest.main()
