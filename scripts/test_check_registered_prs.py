"""Tests for check_registered_prs.py:  python3 -m unittest discover -s scripts"""
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_registered_prs as gate  # noqa: E402

UTC = timezone.utc


def pr(repo, number, merged_at):
    return {"repo": repo, "number": number, "title": "t", "base": "staging",
            "url": f"https://github.com/buyerfy/{repo}/pull/{number}", "merged_at": merged_at}


class RegisteredUrls(unittest.TestCase):
    def test_full_urls_in_any_task_count_case_folded(self):
        urls = gate.registered_urls([
            "- **Link:** https://github.com/buyerfy/buyerfy-backend/pull/2091\n",
            "Merged in https://github.com/Buyerfy/AI-OCR/pull/19, see also https://github.com/buyerfy/buychat/pull/66.",
        ])
        self.assertEqual(urls, {
            "https://github.com/buyerfy/buyerfy-backend/pull/2091",
            "https://github.com/buyerfy/ai-ocr/pull/19",
            "https://github.com/buyerfy/buychat/pull/66",
        })

    def test_a_bare_number_or_an_issue_is_not_a_registration(self):
        self.assertEqual(gate.registered_urls(["backend #1979", "https://github.com/buyerfy/buychat/issues/53"]), set())


class Unregistered(unittest.TestCase):
    since = datetime(2026, 11, 18, tzinfo=UTC)
    before = datetime(2026, 11, 20, tzinfo=UTC)

    def test_only_merged_in_the_window_and_unnamed(self):
        merged = [
            pr("buyerfy-backend", 1, datetime(2026, 11, 19, 10, tzinfo=UTC)),   # named
            pr("buyerfy-backend", 2, datetime(2026, 11, 19, 9, tzinfo=UTC)),    # missing
            pr("buyerfy-backend", 3, None),                                     # closed, not merged
            pr("buyerfy-backend", 4, datetime(2026, 11, 17, tzinfo=UTC)),       # before SINCE
            pr("buyerfy-backend", 5, datetime(2026, 11, 20, 1, tzinfo=UTC)),    # inside the grace period
            pr("ai-ocr", 6, datetime(2026, 11, 18, 8, tzinfo=UTC)),             # missing, older
        ]
        registered = {"https://github.com/buyerfy/buyerfy-backend/pull/1"}
        missing = gate.unregistered(merged, registered, self.since, self.before)
        self.assertEqual([(p["repo"], p["number"]) for p in missing], [("ai-ocr", 6), ("buyerfy-backend", 2)])

    def test_everything_named_reports_nothing(self):
        merged = [pr("buychat", 7, datetime(2026, 11, 19, tzinfo=UTC))]
        self.assertEqual(gate.unregistered(merged, {"https://github.com/buyerfy/buychat/pull/7"}, self.since, self.before), [])


class ParseTime(unittest.TestCase):
    def test_github_z_times(self):
        self.assertEqual(gate.parse_time("2026-11-18T01:27:00Z"), datetime(2026, 11, 18, 1, 27, tzinfo=UTC))
        self.assertIsNone(gate.parse_time(None))


if __name__ == "__main__":
    unittest.main()
