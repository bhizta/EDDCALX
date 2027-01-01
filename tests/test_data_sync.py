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
        self.assertEqual(counts["Thailand"], 20)
        self.assertEqual(counts["Brazil"], 15)
        self.assertEqual(counts["Taiwan"], 10)
        self.assertEqual(counts["Cambodia"], 16)
        self.assertEqual(counts["Vietnam"], 7)
        self.assertEqual(sum(1 for country, date in entries if country == "Philippines" and date.startswith("2027-")), 15)
        self.assertEqual(sum(1 for _, date in entries if date.startswith("2027-")), 124)
        self.assertEqual(sum(1 for _, date in entries if date.startswith("2026-")), 14)

    def test_summary_table_matches_entries(self):
        import re as _re
        rows = _re.findall(r"^\| ([A-Za-z]+) \| (\d+) \| (\d+) \| (\d+) \|", MARKDOWN, _re.M)
        self.assertTrue(rows, "tabel Ringkasan tidak ditemukan")
        entries, _ = parse_operational_markdown(MARKDOWN)
        for country, total, y2026, y2027 in rows:
            self.assertEqual(int(total), sum(1 for c, _ in entries if c == country), country)
            self.assertEqual(int(y2026), sum(1 for c, d in entries if c == country and d.startswith("2026-")), country)
            self.assertEqual(int(y2027), sum(1 for c, d in entries if c == country and d.startswith("2027-")), country)

    def test_philippines_uses_company_dates_not_official_reference(self):
        company = {
            "2027-01-01", "2027-02-06", "2027-02-27", "2027-03-10", "2027-03-11",
            "2027-05-01", "2027-05-17", "2027-05-20", "2027-06-06", "2027-06-07",
            "2027-08-15", "2027-08-31", "2027-09-16", "2027-10-28", "2027-12-25",
        }
        actual = {row["date"] for row in DATA["holidays"] if row["country"] == "Philippines" and row["date"].startswith("2027-")}
        self.assertEqual(actual, company)


class FrontendConfigTests(unittest.TestCase):
    HTML = (ROOT / "index.html").read_text()

    def test_all_destinations_present_in_select(self):
        for country in ("Philippines", "Singapore", "Malaysia", "Brazil", "Thailand", "Vietnam", "Cambodia", "Taiwan"):
            self.assertIn(f'value="{country}"', self.HTML)

    def test_date_inputs_use_text_mask(self):
        self.assertEqual(self.HTML.count('placeholder="DD/MM/YYYY"'), 2)
        self.assertNotIn('class="date-input" type="date"', self.HTML)

    def test_date_inputs_keep_manual_typing_support(self):
        self.assertIn('inputmode="numeric"', self.HTML)
        self.assertIn('maxlength="10"', self.HTML)
        self.assertEqual(self.HTML.count("attachDateMask("), 3)  # 1 definisi + 2 pemanggilan

    def test_calendar_buttons_present_for_both_date_fields(self):
        for field in ("readyDate", "pickupDate"):
            self.assertIn(f'data-for="{field}"', self.HTML)
            self.assertIn(f'id="{field}Picker"', self.HTML)
        self.assertIn("native.showPicker", self.HTML)

    def test_service_plans_match_python_mirror(self):
        from test_calculator import SERVICE_PLANS
        block = self.HTML.split("const servicePlans={", 1)[1].split("};", 1)[0]
        for country, plans in SERVICE_PLANS.items():
            self.assertIn(f"{country}:[", block, country)
            for name, low, high, mode in plans:
                if name == "5DD":
                    continue
                entry = f"{{name:'{name}',min:{low},max:{high},mode:'{mode}'}}"
                self.assertIn(entry, block, f"{country} {name}")
        self.assertIn("{name:'5DD',days:5,mode:'workday',fiveDD:true}", block)

    def test_preorder_toggle_replaces_order_type_select(self):
        self.assertNotIn('orderType', self.HTML)
        self.assertNotIn('Jenis order', self.HTML)
        self.assertIn('<span>Is Preorder?</span>', self.HTML)
        self.assertIn('id="isPreorder"', self.HTML)
        self.assertIn('id="packingDays" type="number" min="0" max="365" value="1" inputmode="numeric" disabled', self.HTML)
        self.assertIn("$('packingDays').disabled=!isPreorder", self.HTML)

    def test_result_date_format_month_name_without_year(self):
        self.assertIn("new Intl.DateTimeFormat('en-US',{month:'long',day:'numeric'})", self.HTML)
        self.assertIn("new Intl.DateTimeFormat('en-GB',{day:'numeric',month:'long'})", self.HTML)
        self.assertNotIn('YEAR_FIRST', self.HTML)
        self.assertNotIn('`${dd}/${mm}/${yyyy}`', self.HTML)

    def test_earliest_box_present(self):
        self.assertIn("Earliest estimation date", self.HTML)

    def test_five_dd_checkbox_label(self):
        self.assertIn("Order setelah 2 pm", self.HTML)


if __name__ == "__main__":
    unittest.main()
