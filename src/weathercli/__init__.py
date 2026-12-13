"""
Пакет weathercli для обработки показаний метеостанции.

Содержит фабрики преобразователей, декораторы,
классы анализа и последовательной обработки данных.
"""

__version__ = "1.0.0"

# Фабрики-замыкания
from .factories import (
    Transformer,
    create_celsius_to_fahrenheit,
    create_rainfall_filter,
    create_pressure_normalizer,
    create_pipeline,
)

# Декораторы
from .decorators import (
    log_calls,
    count_calls,
    retry,
)

# Анализ погодных данных
from .analyzers import WeatherReport

# Последовательная обработка данных
from .pipeline import WeatherPipeline


__all__ = [
    "__version__",
    "Transformer",
    "create_celsius_to_fahrenheit",
    "create_rainfall_filter",
    "create_pressure_normalizer",
    "create_pipeline",
    "log_calls",
    "count_calls",
    "retry",
    "WeatherReport",
    "WeatherPipeline",
]