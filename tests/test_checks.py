import tempfile
import unittest
from pathlib import Path
from repoguard.checks import inspect_repository, score


class InspectRepositoryTests(unittest.TestCase):
    def test_detects_present_files_and_directories(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "README.md").write_text("# Example", encoding="utf-8")
            (root / "LICENSE").write_text("MIT", encoding="utf-8")
            (root / "tests").mkdir()
            (root / ".github" / "workflows").mkdir(parents=True)
            (root / ".github" / "workflows" / "ci.yml").write_text("name: CI", encoding="utf-8")
            (root / "pyproject.toml").write_text("[project]", encoding="utf-8")
            results = {item.key: item.passed for item in inspect_repository(root)}
            self.assertTrue(results["readme"])
            self.assertTrue(results["license"])
            self.assertTrue(results["tests"])
            self.assertTrue(results["ci"])
            self.assertTrue(results["manifest"])
            self.assertFalse(results["contributing"])

    def test_score_is_percentage(self):
        with tempfile.TemporaryDirectory() as directory:
            results = inspect_repository(directory)
            self.assertGreaterEqual(score(results), 0)
            self.assertLessEqual(score(results), 100)

    def test_missing_path_raises(self):
        with self.assertRaises(FileNotFoundError):
            inspect_repository("/path/that/should/not/exist/repoguard-test")


if __name__ == "__main__":
    unittest.main()
