"""
Тесты для пакета pipeline.
"""

import unittest

from weathercli.pipeline import WeatherPipeline
from weathercli.factories import (
    create_celsius_to_fahrenheit,
    create_rainfall_filter,
)


class TestWeatherPipeline(unittest.TestCase):

    def setUp(self):
        self.pipeline = WeatherPipeline([
            create_celsius_to_fahrenheit(),
            create_rainfall_filter(50),
        ])

    def test_length(self):
        self.assertEqual(len(self.pipeline), 2)

    def test_process(self):
        result = self.pipeline.process([0, 10, 20, 30])

        self.assertEqual(result, [50.0, 68.0, 86.0])

    def test_iteration(self):
        transformers = list(self.pipeline)

        self.assertEqual(len(transformers), 2)
        self.assertEqual(
            transformers[0].__name__,
            "convert"
        )
        self.assertEqual(
            transformers[1].__name__,
            "filter_rainfall"
        )


if __name__ == "__main__":
    unittest.main()