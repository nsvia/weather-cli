"""
Тесты для пакета factories.
"""

import unittest

from weathercli.factories import (
    create_celsius_to_fahrenheit,
    create_rainfall_filter,
    create_pressure_normalizer,
    create_pipeline,
)


class TestFactories(unittest.TestCase):

    def test_celsius_to_fahrenheit(self):
        convert = create_celsius_to_fahrenheit()

        result = convert([0, 10, 20, 30])

        self.assertEqual(result, [32.0, 50.0, 68.0, 86.0])

    def test_rainfall_filter(self):
        filter_rain = create_rainfall_filter(5)

        result = filter_rain([2, 5, 8, 3, 12, 30, 10])

        self.assertEqual(result, [5, 8, 12, 30, 10])

    def test_pressure_normalizer(self):
        normalize = create_pressure_normalizer(760)

        result = normalize([750, 760, 770, 780, 790])

        self.assertEqual(result, [-10, 0, 10, 20, 30])

    def test_pipeline(self):
        pipeline = create_pipeline([
            create_celsius_to_fahrenheit(),
            create_rainfall_filter(50),
        ])

        result = pipeline([0, 10, 20, 30])

        self.assertEqual(result, [50.0, 68.0, 86.0])


if __name__ == "__main__":
    unittest.main()