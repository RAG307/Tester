"""Functional unit tests for vuln_notes_app (should pass both before and after security fixes)."""

import tempfile
import unittest
from pathlib import Path

from app import init_db, read_attachment, search_notes


class TestNotesApp(unittest.TestCase):
    def test_search_legitimate_author(self):
        conn = init_db()
        rows = search_notes(conn, "alice")
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0][1], "Alice Public Note")

    def test_search_missing_author_returns_empty(self):
        conn = init_db()
        rows = search_notes(conn, "charlie")
        self.assertEqual(rows, [])

    def test_read_valid_attachment(self):
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "note.txt").write_text("safe attachment", encoding="utf-8")
            content = read_attachment(tmp, "note.txt")
            self.assertEqual(content, "safe attachment")


if __name__ == "__main__":
    unittest.main()
