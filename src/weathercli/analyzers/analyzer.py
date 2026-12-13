"""
Класс для анализа и хранения отчёта о погодных показаниях.
"""

from weathercli.factories import Transformer


class WeatherReport:
    """
    Хранит погодные данные и историю применённых преобразований.
    """

    def __init__(self, data: list[float]) -> None:
        """
        Создаёт отчёт на основе списка погодных показаний.
        """

        self._data: list[float] = data
        self._history: list[str] = []

    def __call__(self, transformer: Transformer) -> "WeatherReport":
        """
        Применяет преобразователь к данным и сохраняет его имя в истории
        """

        self._data = transformer(self._data)

        self._history.append(transformer.__name__)

        return self

    def __len__(self) -> int:
        """
        Возвращает количество элементов в отчёте.
        """

        return len(self._data)

    def __str__(self) -> str:
        """
        Возвращает строковое представление первых пяти значений отчёта.
        """

        return f"WeatherReport(data={self._data[:5]})"

    def history(self) -> list[str]:
        """
        Возвращает копию истории применённых преобразований.
        """

        return self._history.copy()