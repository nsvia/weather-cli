"""
Фабрики-замыкания для обработки показаний метеостанции.
"""

from collections.abc import Callable, Sequence

#Тип одного преобразователя данных
Transformer = Callable[[list[float]], list[float]]


def create_celsius_to_fahrenheit() -> Transformer:
    """
    Создает преобразователь температуры из градусов Цельсия в градусы Фаренгейта.
    """
    def convert(data: list[float]) -> list[float]:
        result = []

        for value in data:
            result.append(value * 9 / 5 + 32)

        return result

    return convert


def create_rainfall_filter(min_mm: float) -> Transformer:
    """
    Создаёт фильтр осадков, оставляющий значения не меньше min_mm.
    """
    def filter_rainfall(data: list[float]) -> list[float]:
        result = []

        for value in data:
            if value >= min_mm:
                result.append(value)

        return result

    return filter_rainfall


def create_pressure_normalizer(reference) -> Transformer:
    """
    Создаёт преобразователь для нормализации атмосферного давления.
    """
    def normalize(data:list[float]) -> list[float]:
        result = []

        for value in data:
            result.append(value - reference)

        return result

    return normalize


def create_pipeline(transformers: Sequence[Transformer]) -> Transformer:
    """
    Создаёт конвейер последовательного применения преобразователей.
    """
    def pipeline(data: list[float]) -> list[float]:
        result = data

        for transformer in transformers:
            result = transformer(result)

        return result

    return pipeline