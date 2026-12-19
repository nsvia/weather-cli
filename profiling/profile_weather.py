import cProfile
import pstats
import timeit

from pathlib import Path
import sys

# Добавляем папку src для импорта пакета при запуске скрипта.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from weathercli.factories.transformers import (
    create_celsius_to_fahrenheit,
    create_rainfall_filter,
    create_pressure_normalizer,
    create_pipeline,
)


# Тестовые данные метеостанции.
weather_data = [
    12.5, 18.0, 7.3, 25.0, 10.5, 30.0,
] * 1000


# Создаём преобразователи.
to_fahrenheit = create_celsius_to_fahrenheit()
rainfall_filter = create_rainfall_filter(10)
pressure_normalizer = create_pressure_normalizer(1000)

# Создаём конвейер.
weather_pipeline = create_pipeline([
    to_fahrenheit,
    rainfall_filter,
    pressure_normalizer,
])


def process_weather():
    """Выполняет обработку показаний метеостанции."""
    return weather_pipeline(weather_data)


def main():
    # Профилирование с помощью cProfile.
    print("=== ПРОФИЛИРОВАНИЕ С ПОМОЩЬЮ cProfile ===")

    profiler = cProfile.Profile()
    profiler.enable()

    process_weather()

    profiler.disable()

    stats = pstats.Stats(profiler)
    stats.sort_stats("cumulative")
    stats.print_stats(10)

    # Измерение времени с помощью timeit.
    print("\n=== ИЗМЕРЕНИЕ ВРЕМЕНИ С ПОМОЩЬЮ timeit ===")

    number = 1000

    operations = {
        "Перевод Цельсия в Фаренгейт": to_fahrenheit,
        "Фильтрация осадков": rainfall_filter,
        "Нормализация давления": pressure_normalizer,
        "Полный конвейер": weather_pipeline,
    }

    for name, operation in operations.items():
        execution_time = timeit.timeit(
            lambda: operation(weather_data),
            number=number
        )

        print(f"{name}: {execution_time:.6f} сек. "
              f"за {number} повторений")


if __name__ == "__main__":
    main()
