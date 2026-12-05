"""Regression checks for the private feedback inbox; no model or network required."""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location("feedback", Path(__file__).parents[1] / "scripts/review-feedback.py")
feedback = importlib.util.module_from_spec(spec)
spec.loader.exec_module(feedback)


def issue(number, body="Please clarify the example."):
    return {"number": number, "title": "Notebook example", "body": body, "updated_at": "2026-12-05T12:00:00Z"}


def review(material):
    return {"topic": "research", "summary": "The contributor requests an example.", "next_step": "Review the notebook example."}


class FeedbackTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)

    def test_limit_resume_no_duplicate_and_later_edit(self):
        issues = [issue(1), issue(2)]
        fetch = lambda since: issues
        self.assertEqual(feedback.batch(self.folder, 1, fetch, review), ([1], True))
        self.assertFalse((self.folder / "cursor.json").exists())
        self.assertEqual(feedback.batch(self.folder, 1, fetch, review), ([2], False))
        self.assertEqual(feedback.batch(self.folder, 1, fetch, review), ([], False))
        issues[0] = issue(1, "An edited suggestion.")
        self.assertEqual(feedback.batch(self.folder, 1, fetch, review), ([1], False))

    def test_failure_leaves_only_unfinished_work(self):
        def intermittent(material):
            if material["body"] == "second":
                raise RuntimeError("temporary failure")
            return review(material)

        fetch = lambda since: [issue(1), issue(2, "second")]
        with self.assertRaises(RuntimeError):
            feedback.batch(self.folder, 5, fetch, intermittent)
        self.assertFalse((self.folder / "cursor.json").exists())
        self.assertEqual(feedback.batch(self.folder, 5, fetch, review), ([2], False))

    def test_only_bounded_public_text_goes_to_model(self):
        item = {**issue(3, "X" * 8200), "user": {"login": "irrelevant"}, "title": "T" * 350}
        seen = []
        def observe(material):
            seen.append(material)
            return review(material)

        feedback.batch(self.folder, 5, lambda since: [item], observe)
        self.assertEqual(seen, [{"title": "T" * 300, "body": "X" * 8000, "excerpt_truncated": True}])
        self.assertTrue(json.loads((self.folder / "3.json").read_text())["excerpt_truncated"])
        self.assertEqual((self.folder / "3.json").stat().st_mode & 0o077, 0)
