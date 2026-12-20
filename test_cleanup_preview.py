import importlib.util
from datetime import date
from pathlib import Path
import unittest

file = Path(__file__).resolve().parent / "cleanup_preview.py"
spec = importlib.util.spec_from_file_location("cleanup_preview", file)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def entry(ident, day="2026-12-31", title="12.31｜Song set", **overrides):
    return dict({"id": ident, "title": title, "playlist_date": day,
        "kind": "daily-discovery", "created_by": "assistant",
        "verified_creation": True}, **overrides)


class CleanupPreviewTests(unittest.TestCase):
    today = date(2027, 1, 1)

    def test_only_verified_expired_yesterday(self):
        rows = [
            entry("valid"), entry("own", created_by="user"),
            entry("unknown", verified_creation=False), entry("keep", keep=True),
            entry("today", "2027-01-01", "01.01｜Today"),
            entry("future", "2027-01-02", "01.02｜Future"),
            entry("undated", title="Old set"), entry("wrong", title="12.30｜Old"),
            entry("duplicate"), entry("duplicate")]
        result = module.plan(rows, self.today)
        self.assertEqual(["valid"], [x["id"] for x in result["candidates"]])
        self.assertEqual(9, len(result["skipped"]))
        self.assertEqual("dry-run", result["mode"])

    def test_bad_and_noncanonical_records(self):
        rows = [None, {}, entry("invalid", "2026-02-31"), entry("weird", "20261231")]
        self.assertEqual([], module.plan(rows, self.today)["candidates"])
        with self.assertRaises(ValueError):
            module.plan({"records": rows}, self.today)
