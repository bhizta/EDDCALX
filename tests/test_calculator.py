import json
import unittest
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "public-holidays.json").read_text())


def is_workday(day: date, country: str) -> bool:
    if day.weekday() >= 5:
        return False
    holidays = {
        date.fromisoformat(item["date"])
        for item in DATA["holidays"]
        if item["country"] == country
    }
    return day not in holidays


def next_workday(day: date, country: str) -> date:
    while not is_workday(day, country):
        day += timedelta(days=1)
    return day


def add_workdays_after(start: date, count: int, country: str) -> date:
    current, done = start, 0
    while done < count:
        current += timedelta(days=1)
        if is_workday(current, country):
            done += 1
    return current


def ordinary_order(ready: date, after_noon: bool) -> date:
    if after_noon:
        ready += timedelta(days=1)
    return next_workday(ready, "Indonesia")


def preorder(ready: date, count: int) -> date:
    return add_workdays_after(ready, count, "Indonesia")


def service_date(pickup: date, country: str, days: int, mode: str) -> date:
    if mode == "calendar":
        return pickup + timedelta(days=days)
    return add_workdays_after(pickup, days, country)


class PackingTests(unittest.TestCase):
    def test_ordinary_before_noon_on_workday_same_day(self):
        self.assertEqual(ordinary_order(date(2027, 1, 4), False), date(2027, 1, 4))

    def test_ordinary_after_noon_skips_to_next_workday(self):
        self.assertEqual(ordinary_order(date(2027, 1, 4), True), date(2027, 1, 6))

    def test_ordinary_before_noon_on_holiday_moves_forward(self):
        self.assertEqual(ordinary_order(date(2027, 1, 1), False), date(2027, 1, 4))

    def test_preorder_starts_next_day_and_skips_holiday_weekend(self):
        self.assertEqual(preorder(date(2026, 12, 31), 1), date(2027, 1, 4))

    def test_four_workdays_from_friday_ends_thursday(self):
        self.assertEqual(preorder(date(2027, 1, 8), 4), date(2027, 1, 14))

    def test_zero_preorder_days_returns_ready_date(self):
        self.assertEqual(preorder(date(2027, 1, 4), 0), date(2027, 1, 4))


class PickupServiceTests(unittest.TestCase):
    def test_philippines_fbs_and_standard_workdays(self):
        pickup = date(2027, 1, 4)
        self.assertEqual(service_date(pickup, "Philippines", 12, "workday"), date(2027, 1, 20))
        self.assertEqual(service_date(pickup, "Philippines", 18, "workday"), date(2027, 1, 28))

    def test_malaysia_fbs_calendar_and_standard_workdays(self):
        pickup = date(2027, 1, 4)
        self.assertEqual(service_date(pickup, "Malaysia", 7, "calendar"), date(2027, 1, 11))
        self.assertEqual(service_date(pickup, "Malaysia", 25, "workday"), date(2027, 2, 9))

    def test_singapore_standard_and_doorstep_workdays(self):
        pickup = date(2027, 1, 4)
        self.assertEqual(service_date(pickup, "Singapore", 25, "workday"), date(2027, 2, 8))
        self.assertEqual(service_date(pickup, "Singapore", 10, "workday"), date(2027, 1, 18))

    def test_all_entered_philippines_2027_dates_are_holidays(self):
        dates = {
            date.fromisoformat(item["date"])
            for item in DATA["holidays"]
            if item["country"] == "Philippines" and item["date"].startswith("2027-")
        }
        self.assertEqual(len(dates), 18)
        self.assertTrue(all(not is_workday(day, "Philippines") for day in dates if day.weekday() < 5))

    def test_philippines_date_not_in_input_is_not_added_as_holiday(self):
        self.assertTrue(is_workday(date(2027, 2, 25), "Philippines"))
        self.assertTrue(is_workday(date(2027, 2, 26), "Philippines"))


if __name__ == "__main__":
    unittest.main()
