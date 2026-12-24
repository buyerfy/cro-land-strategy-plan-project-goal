"""Tests for check_structure.py:  python3 -m unittest discover -s scripts"""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_structure  # noqa: E402

GOAL = """# G-001 · Goal one

- **Status:** Active
- **Owner:** the owner
- **Updated:** 2026-11-12

## Projects
- P-001 · Project one
"""
PROJECT = """# P-001 · Project one

- **Status:** Active
- **Goal:** G-001 · Goal one
- **Updated:** 2026-11-12

## Tasks
- T-001 · Task one
"""
TASK = """# T-001 · Task one

- **Status:** Done
- **Project:** P-001 · Project one
- **Updated:** 2026-11-12
"""
GOAL_INDEX = "| ID | Goal | Status | Projects |\n|---|---|---|---|\n| [G-001](goals/G-001-goal-one.md) | Goal one | Active | P-001 |\n"
PROJECT_INDEX = "| ID | Project | Goal | Status |\n|---|---|---|---|\n| [P-001](projects/P-001-project-one.md) | Project one | G-001 | Active |\n"
TASK_INDEX = "| ID | Task | Project | Status |\n|---|---|---|---|\n| [T-001](tasks/T-001-task-one.md) | Task one | P-001 | Done |\n"


class CheckStructureTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.files = {
            "goals/G-001-goal-one.md": GOAL,
            "projects/P-001-project-one.md": PROJECT,
            "tasks/T-001-task-one.md": TASK,
            "odrzavanje-goal.md": GOAL_INDEX,
            "odrzavanje-project.md": PROJECT_INDEX,
            "odrzavanje-task.md": TASK_INDEX,
        }

    def tearDown(self):
        self._tmp.cleanup()

    def run_check(self):
        for name, text in self.files.items():
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        return check_structure.check(self.root)

    def test_consistent_tree_has_no_errors_or_warnings(self):
        report = self.run_check()
        self.assertEqual([], report.errors)
        self.assertEqual([], report.warnings)

    def test_status_differs_between_index_and_file(self):
        self.files["odrzavanje-task.md"] = TASK_INDEX.replace("| Done |", "| Active |")
        self.assertIn("T-001 is 'Active' in the index but 'Done' in its file", "\n".join(self.run_check().errors))

    def test_unknown_status(self):
        self.files["tasks/T-001-task-one.md"] = TASK.replace("Done", "Finished")
        self.assertIn("Status is 'Finished'", "\n".join(self.run_check().errors))

    def test_missing_parent(self):
        self.files["tasks/T-001-task-one.md"] = TASK.replace("P-001 · Project one", "P-009 · Nothing")
        self.assertIn("Project P-009 does not exist", "\n".join(self.run_check().errors))

    def test_file_without_index_row(self):
        self.files["odrzavanje-task.md"] = TASK_INDEX.splitlines()[0] + "\n"
        self.assertIn("T-001 (tasks/T-001-task-one.md) has no row", "\n".join(self.run_check().errors))

    def test_row_without_file(self):
        self.files["odrzavanje-task.md"] = TASK_INDEX + "| [T-002](tasks/T-002-ghost.md) | Ghost | P-001 | Proposed |\n"
        self.assertIn("row T-002 has no file", "\n".join(self.run_check().errors))

    def test_title_and_file_name_disagree(self):
        self.files["tasks/T-001-task-one.md"] = TASK.replace("# T-001", "# T-002")
        self.assertIn("title says T-002", "\n".join(self.run_check().errors))

    def test_bad_file_name(self):
        self.files["tasks/T-1-Task.md"] = TASK
        self.assertIn("file name must be", "\n".join(self.run_check().errors))

    def test_bad_updated_date_is_an_error_missing_is_a_warning(self):
        self.files["tasks/T-001-task-one.md"] = TASK.replace("2026-11-12", "12.11.2026.")
        self.assertIn("Updated is '12.11.2026.'", "\n".join(self.run_check().errors))
        self.files["tasks/T-001-task-one.md"] = TASK.replace("- **Updated:** 2026-11-12\n", "")
        report = self.run_check()
        self.assertEqual([], report.errors)
        self.assertIn("has no Updated line", "\n".join(report.warnings))

    def test_parent_does_not_list_child_is_a_warning(self):
        self.files["goals/G-001-goal-one.md"] = GOAL.replace("- P-001 · Project one\n", "")
        report = self.run_check()
        self.assertEqual([], report.errors)
        self.assertIn("## Projects does not list P-001", "\n".join(report.warnings))


if __name__ == "__main__":
    unittest.main()
