"""
Тесты для пакета decorators.
"""

import unittest

from weathercli.decorators import log_calls, count_calls, retry


class TestDecorators(unittest.TestCase):

    def test_log_calls(self):
        @log_calls
        def add(a, b):
            return a + b

        result = add(5, 3)

        self.assertEqual(result, 8)

    def test_count_calls(self):
        @count_calls
        def multiply(a, b):
            return a * b

        multiply(2, 3)
        multiply(4, 5)
        multiply(6, 7)

        self.assertEqual(multiply.call_count, 3)

    def test_retry_success(self):
        @retry(times=3)
        def get_value():
            return 100

        self.assertEqual(get_value(), 100)

    def test_retry_after_errors(self):
        attempts = 0

        @retry(times=3)
        def unstable_function():
            nonlocal attempts
            attempts += 1

            if attempts < 3:
                raise ValueError("Временная ошибка")

            return "Успех"

        result = unstable_function()

        self.assertEqual(result, "Успех")
        self.assertEqual(attempts, 3)


if __name__ == "__main__":
    unittest.main()