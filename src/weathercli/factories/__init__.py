"""
Пакет фабрик-замыканий для обработки погодных данных.
"""

from .transformers import (
    Transformer,
    create_celsius_to_fahrenheit,
    create_pipeline,
    create_pressure_normalizer,
    create_rainfall_filter
)

__all__ = [
    "Transformer",
    "create_celsius_to_fahrenheit",
    "create_rainfall_filter",
    "create_pressure_normalizer",
    "create_pipeline"
]