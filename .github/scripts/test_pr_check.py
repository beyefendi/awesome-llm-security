#!/usr/bin/env python3
"""Unit tests for mechanical list-entry checks. No network."""

from __future__ import annotations

import importlib.util
import os
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

SPEC = importlib.util.spec_from_file_location(
    "pr_check", Path(__file__).with_name("pr-check.py")
)
pr_check = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
sys.modules["pr_check"] = pr_check
SPEC.loader.exec_module(pr_check)


GOOD_GITHUB = (
    "- ![GitHub Repo stars](https://img.shields.io/github/stars/example/tool?style=social) "
    "[**Tool**](https://github.com/example/tool): Short one-line description"
)
GOOD_LINK = "- [**Lab**](https://example.com/lab): Short one-line description"


class ClassifyLineTests(unittest.TestCase):
    def test_good_github_line(self):
        entry = pr_check.classify_line("emerging.md", 10, GOOD_GITHUB)
        self.assertIsNotNone(entry)
        self.assertEqual(entry.kind, "github")
        self.assertEqual(entry.findings, [])

    def test_leading_space_is_error_and_still_parsed(self):
        entry = pr_check.classify_line("emerging.md", 10, " " + GOOD_GITHUB)
        self.assertIsNotNone(entry)
        self.assertEqual(entry.kind, "github")
        self.assertEqual(entry.owner, "example")
        self.assertTrue(any(f.level == "error" and "leading space" in f.message for f in entry.findings))

    def test_trailing_whitespace_is_warning(self):
        entry = pr_check.classify_line("README.md", 4, GOOD_LINK + "  ")
        self.assertIsNotNone(entry)
        self.assertTrue(any(f.level == "warn" and "trailing whitespace" in f.message for f in entry.findings))


class SectionBoundTests(unittest.TestCase):
    def test_inside_section(self):
        text = "\n".join(
            [
                "### Defensive",
                GOOD_LINK,
                "",
                "---",
                "",
                "### Next",
            ]
        )
        self.assertFalse(pr_check.outside_section(text, 2))

    def test_after_closing_divider(self):
        text = "\n".join(
            [
                "### Defensive",
                "- [**RedactMint**](https://redactmint.pages.dev/): Client-side redactor",
                "",
                "---",
                GOOD_LINK,
                "",
                "### Next",
            ]
        )
        self.assertTrue(pr_check.outside_section(text, 5))


class DescriptionLinkTests(unittest.TestCase):
    def test_extra_markdown_link_warns(self):
        entry = pr_check.AddedEntry(
            file="README.md",
            line_no=1,
            raw=GOOD_LINK,
            kind="link_only",
            name="Lab",
            desc="Builds deny rules (by [Alook](https://github.com/alookai/alook))",
        )
        pr_check.check_entry(entry, set(), GOOD_LINK)
        self.assertTrue(any(f.level == "warn" and "link or URL" in f.message for f in entry.findings))


class SameDayBatchTests(unittest.TestCase):
    def test_warns_when_author_opened_two_prs_same_day(self):
        pulls = [
            {"number": 194, "created_at": "2026-12-30T15:24:18Z", "user": {"login": "samliumay"}},
            {"number": 193, "created_at": "2026-12-30T15:24:14Z", "user": {"login": "samliumay"}},
            {"number": 191, "created_at": "2026-12-30T09:47:03Z", "user": {"login": "SparshKesari"}},
        ]
        env = {
            "GITHUB_REPOSITORY": "beyefendi/awesome-llm-security",
            "PR_AUTHOR": "samliumay",
            "PR_CREATED_AT": "2026-12-30T15:24:18Z",
            "PR_NUMBER": "194",
        }
        with patch.dict(os.environ, env, clear=False), patch.object(pr_check, "github_api", return_value=pulls):
            finding = pr_check.same_day_batch_finding()
        self.assertIsNotNone(finding)
        self.assertEqual(finding.level, "warn")
        self.assertIn("#193", finding.message)
        self.assertIn("#194", finding.message)

    def test_no_warning_for_single_pr(self):
        pulls = [
            {"number": 191, "created_at": "2026-12-30T09:47:03Z", "user": {"login": "SparshKesari"}},
        ]
        env = {
            "GITHUB_REPOSITORY": "beyefendi/awesome-llm-security",
            "PR_AUTHOR": "SparshKesari",
            "PR_CREATED_AT": "2026-12-30T09:47:03Z",
            "PR_NUMBER": "191",
        }
        with patch.dict(os.environ, env, clear=False), patch.object(pr_check, "github_api", return_value=pulls):
            self.assertIsNone(pr_check.same_day_batch_finding())


if __name__ == "__main__":
    unittest.main()
