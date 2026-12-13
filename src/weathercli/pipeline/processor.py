"""
Класс для последовательной обработки погодных данных.
"""

from collections.abc import Sequence, Iterator
from weathercli.factories import Transformer

class WeatherPipeline:
    """
    Выполняет последовательное применение преобразователей к данным.
    """

    def __init__(self, transformers: Sequence[Transformer]) -> None:
        """
        Создаёт конвейер из списка преобразователей
        """
        self.transformers = transformers

    def process(self, data: list[float]) -> list[float]:
        """
        Последовательно применяет все преобразователи к данным.
        """
        result = data

        for transformer in self.transformers:
            result = transformer(result)

        return result

    def __len__(self) -> int:
        """
        Возвращает количество элементов в конвейере.
        """
        return len(self.transformers)

    def __iter__(self) -> Iterator[Transformer]:
        """
        Позволяет перебирать преобразователи конвейера.
        """

        return iter(self.transformers)
