"""
Тесты для пакета analyzers.
"""

import unittest

from weathercli.analyzers import WeatherReport
from weathercli.factories import (
    create_celsius_to_fahrenheit,
    create_rainfall_filter,
)


class TestWeatherReport(unittest.TestCase):

    def setUp(self):
        self.report = WeatherReport([10, 15, 20, 25, 30, 35])

    def test_length(self):
        self.assertEqual(len(self.report), 6)

    def test_string_representation(self):
        self.assertEqual(
            str(self.report),
            "WeatherReport(data=[10, 15, 20, 25, 30])"
        )

    def test_apply_transformer(self):
        self.report(create_celsius_to_fahrenheit())

        self.assertEqual(
            str(self.report),
            "WeatherReport(data=[50.0, 59.0, 68.0, 77.0, 86.0])"
        )

    def test_history(self):
        self.report(create_celsius_to_fahrenheit())
        self.report(create_rainfall_filter(60))

        self.assertEqual(
            self.report.history(),
            ["convert", "filter_rainfall"]
        )


if __name__ == "__main__":
    unittest.main()