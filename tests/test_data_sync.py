"""Memastikan daftar di `public holiday.md` sama persis dengan `public-holidays.json`."""

import json
import re
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "public-holidays.json").read_text())
MARKDOWN = (ROOT / "public holiday.md").read_text()

ENTRY = re.compile(r"^- (\d{4}-\d{2}-\d{2}) — (.+)$")


def parse_operational_markdown(text):
    """Kembalikan (entri, urutan) dari heading `## Negara` dan subbagian `### Tahun`."""
    entries = []
    by_section = {}
    country = None
    year = None
    for line in text.splitlines():
        heading = re.match(r"^## (.+)$", line)
        if heading:
            country = heading.group(1).strip()
            year = None
            by_section.setdefault((country, year), [])
            continue
        subheading = re.match(r"^### (\d{4})$", line)
        if subheading:
            year = subheading.group(1)
            by_section.setdefault((country, year), [])
            continue
        match = ENTRY.match(line.strip())
        if match and country and year:
            date, name = match.groups()
            entries.append((country, date))
            by_section[(country, year)].append(date)
    return entries, by_section


class MarkdownJsonSyncTests(unittest.TestCase):
    def test_markdown_entries_match_json_exactly(self):
        entries, _ = parse_operational_markdown(MARKDOWN)
        md_counter = Counter(entries)
        json_counter = Counter((row["country"], row["date"]) for row in DATA["holidays"])
        self.assertEqual(md_counter, json_counter)

    def test_no_duplicate_or_invalid_dates(self):
        entries, _ = parse_operational_markdown(MARKDOWN)
        self.assertEqual(len(entries), len(set(entries)))
        self.assertTrue(all(re.fullmatch(r"\d{4}-\d{2}-\d{2}", date) for _, date in entries))

    def test_dates_sorted_and_years_match_subsections(self):
        _, by_section = parse_operational_markdown(MARKDOWN)
        for (country, year), dates in by_section.items():
            self.assertEqual(dates, sorted(dates), f"{country} {year} tidak urut")
            self.assertTrue(all(date.startswith(year) for date in dates), f"{country} {year} salah tahun")

    def test_known_counts(self):
        entries, _ = parse_operational_markdown(MARKDOWN)
        counts = Counter(country for country, _ in entries)
        self.assertEqual(counts["Philippines"], 19)
        self.assertEqual(sum(1 for country, date in entries if country == "Philippines" and date.startswith("2027-")), 15)
        self.assertEqual(sum(1 for _, date in entries if date.startswith("2027-")), 124)
        self.assertEqual(sum(1 for _, date in entries if date.startswith("2026-")), 7)

    def test_philippines_uses_company_dates_not_official_reference(self):
        company = {
            "2027-01-01", "2027-02-06", "2027-02-27", "2027-03-10", "2027-03-11",
            "2027-05-01", "2027-05-17", "2027-05-20", "2027-06-06", "2027-06-07",
            "2027-08-15", "2027-08-31", "2027-09-16", "2027-10-28", "2027-12-25",
        }
        actual = {row["date"] for row in DATA["holidays"] if row["country"] == "Philippines" and row["date"].startswith("2027-")}
        self.assertEqual(actual, company)


if __name__ == "__main__":
    unittest.main()
