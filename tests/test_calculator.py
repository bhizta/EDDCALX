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


# Cermin dari servicePlans di index.html (name, min, max, mode)
SERVICE_PLANS = {
    "Philippines": [("Standard International", 9, 18, "workday"), ("FBS", 4, 12, "workday")],
    "Malaysia": [
        ("Standard International", 9, 25, "workday"),
        ("FBS", 1, 7, "calendar"),
        ("5DD", 5, 5, "workday"),
    ],
    "Singapore": [("Standard International", 9, 25, "workday"), ("Doorstep Delivery", 5, 10, "workday")],
    "Brazil": [("Standard International", 30, 50, "calendar")],
    "Thailand": [("Standard International", 7, 15, "calendar")],
    "Vietnam": [("Standard International", 7, 15, "calendar")],
    "Cambodia": [("Standard International", 7, 15, "calendar")],
    "Taiwan": [("Standard International", 5, 14, "workday")],
}


def five_dd_d0(purchase: date, after_2pm: bool, country: str = "Malaysia") -> date:
    """D0: sebelum 14.00 pada hari kerja dikirim hari yang sama, selain itu hari kerja berikutnya."""
    if not after_2pm and is_workday(purchase, country):
        return purchase
    return next_workday(purchase + timedelta(days=1), country)


def five_dd(purchase: date, after_2pm: bool) -> tuple:
    d0 = five_dd_d0(purchase, after_2pm)
    return d0, add_workdays_after(d0, 5, "Malaysia")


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
    PICKUP = date(2027, 1, 4)

    def test_every_destination_has_min_and_max_dates(self):
        for country, plans in SERVICE_PLANS.items():
            for name, low, high, mode in plans:
                with self.subTest(country=country, service=name):
                    self.assertLessEqual(low, high)
                    earliest = service_date(self.PICKUP, country, low, mode)
                    latest = service_date(self.PICKUP, country, high, mode)
                    self.assertLessEqual(earliest, latest)

    def test_philippines_ranges(self):
        pickup = self.PICKUP
        self.assertEqual(service_date(pickup, "Philippines", 9, "workday"), date(2027, 1, 15))
        self.assertEqual(service_date(pickup, "Philippines", 18, "workday"), date(2027, 1, 28))
        self.assertEqual(service_date(pickup, "Philippines", 4, "workday"), date(2027, 1, 8))
        self.assertEqual(service_date(pickup, "Philippines", 12, "workday"), date(2027, 1, 20))

    def test_malaysia_ranges(self):
        pickup = self.PICKUP
        self.assertEqual(service_date(pickup, "Malaysia", 9, "workday"), date(2027, 1, 18))
        self.assertEqual(service_date(pickup, "Malaysia", 25, "workday"), date(2027, 2, 9))
        self.assertEqual(service_date(pickup, "Malaysia", 1, "calendar"), date(2027, 1, 5))
        self.assertEqual(service_date(pickup, "Malaysia", 7, "calendar"), date(2027, 1, 11))

    def test_singapore_ranges(self):
        pickup = self.PICKUP
        self.assertEqual(service_date(pickup, "Singapore", 9, "workday"), date(2027, 1, 15))
        self.assertEqual(service_date(pickup, "Singapore", 25, "workday"), date(2027, 2, 8))
        self.assertEqual(service_date(pickup, "Singapore", 5, "workday"), date(2027, 1, 11))
        self.assertEqual(service_date(pickup, "Singapore", 10, "workday"), date(2027, 1, 18))

    def test_calendar_day_destinations(self):
        pickup = self.PICKUP
        self.assertEqual(service_date(pickup, "Brazil", 30, "calendar"), date(2027, 2, 3))
        self.assertEqual(service_date(pickup, "Brazil", 50, "calendar"), date(2027, 2, 23))
        for country in ("Thailand", "Vietnam", "Cambodia"):
            with self.subTest(country=country):
                self.assertEqual(service_date(pickup, country, 7, "calendar"), date(2027, 1, 11))
                self.assertEqual(service_date(pickup, country, 15, "calendar"), date(2027, 1, 19))

    def test_taiwan_workdays(self):
        pickup = self.PICKUP
        self.assertEqual(service_date(pickup, "Taiwan", 5, "workday"), date(2027, 1, 11))
        self.assertEqual(service_date(pickup, "Taiwan", 14, "workday"), date(2027, 1, 22))

    def test_malaysia_5dd_before_2pm_ships_same_day(self):
        d0, d5 = five_dd(date(2027, 1, 7), False)
        self.assertEqual(d0, date(2027, 1, 7))
        self.assertEqual(d5, date(2027, 1, 14))

    def test_malaysia_5dd_after_2pm_starts_next_workday(self):
        d0, d5 = five_dd(date(2027, 1, 7), True)
        self.assertEqual(d0, date(2027, 1, 8))
        self.assertEqual(d5, date(2027, 1, 15))

    def test_malaysia_5dd_purchase_on_holiday_starts_next_workday(self):
        d0, d5 = five_dd(date(2027, 1, 1), False)
        self.assertEqual(d0, date(2027, 1, 4))
        self.assertEqual(d5, date(2027, 1, 12))

    def test_all_entered_philippines_2027_dates_are_holidays(self):
        dates = {
            date.fromisoformat(item["date"])
            for item in DATA["holidays"]
            if item["country"] == "Philippines" and item["date"].startswith("2027-")
        }
        self.assertEqual(len(dates), 15)
        self.assertTrue(all(not is_workday(day, "Philippines") for day in dates if day.weekday() < 5))

    def test_philippines_date_not_in_input_is_not_added_as_holiday(self):
        self.assertTrue(is_workday(date(2027, 2, 25), "Philippines"))
        self.assertTrue(is_workday(date(2027, 2, 26), "Philippines"))


if __name__ == "__main__":
    unittest.main()
