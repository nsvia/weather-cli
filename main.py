
"""
Главный модуль консольного приложения Weather CLI.
"""

import argparse
import logging
import statistics
import sys
from functools import wraps
from pathlib import Path
from typing import Callable

from weathercli import (
    __version__,
    WeatherPipeline,
    WeatherReport,
    create_celsius_to_fahrenheit,
    create_pressure_normalizer,
    create_rainfall_filter,
)


Transformer = Callable[[list[float]], list[float]]


def parse_args() -> argparse.Namespace:
    """Создаёт парсер аргументов командной строки."""

    parser = argparse.ArgumentParser(
        description="Weather CLI — программа для обработки показаний метеостанции.",
        epilog=(
            "Пример использования:\n"
            "python main.py -i data/input.txt --mode process --min-mm 10"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    parser.add_argument(
        "-i", "--input",
        type=str,
        required=True,
        help="Путь к входному файлу с погодными данными.",
    )
    parser.add_argument(
        "-o", "--output",
        type=str,
        default="data/output.txt",
        help="Путь к выходному файлу.",
    )
    parser.add_argument(
        "-m", "--mode",
        choices=["process", "analyze", "stats"],
        default="process",
        help="Режим работы программы.",
    )
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Включить подробный вывод информации.",
    )
    parser.add_argument(
        "--min-mm",
        type=float,
        default=None,
        help="Минимальное количество осадков в миллиметрах.",
    )
    parser.add_argument(
        "--reference",
        type=float,
        default=None,
        help="Опорное значение атмосферного давления.",
    )
    parser.add_argument(
        "--fahrenheit",
        action="store_true",
        help="Преобразовать температуру из Цельсия в Фаренгейт.",
    )

    return parser.parse_args()


def setup_logging(verbose: bool) -> None:
    """Настраивает запись сообщений в журнал."""

    log_path = Path("data/app.log")
    log_path.parent.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        filename=log_path,
        filemode="a",
        level=logging.DEBUG if verbose else logging.INFO,
        format="[%(asctime)s] [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        encoding="utf-8",
        force=True,
    )


def read_input_file(file_path: Path) -> list[float]:
    """Читает числовые данные из входного файла."""

    if not file_path.exists():
        raise FileNotFoundError(
            f"Входной файл не найден: {file_path}"
        )

    if file_path.is_dir():
        raise IsADirectoryError(
            f"Вместо входного файла указана папка: {file_path}"
        )

    if not file_path.is_file():
        raise FileNotFoundError(
            f"Указанный путь не является файлом: {file_path}"
        )

    data = []

    with file_path.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            line = line.strip()

            if not line:
                continue

            try:
                data.append(float(line))
            except ValueError as error:
                raise ValueError(
                    f"Некорректное значение в строке "
                    f"{line_number}: {line}"
                ) from error

    if not data:
        logging.warning("Входной файл пуст: %s", file_path)

    return data


def build_transformers(
    args: argparse.Namespace,
) -> list[Transformer]:
    """Создаёт список преобразователей на основе аргументов."""

    transformers = []

    if args.fahrenheit:
        transformers.append(create_celsius_to_fahrenheit())

    if args.min_mm is not None:
        transformers.append(create_rainfall_filter(args.min_mm))

    if args.reference is not None:
        transformers.append(create_pressure_normalizer(args.reference))

    return transformers


def process_mode(
    data: list[float],
    transformers: list[Transformer],
    verbose: bool = False,
) -> list[float]:
    """Выполняет последовательную обработку данных через конвейер."""

    if not transformers:
        logging.warning(
            "Преобразователи не заданы — возвращаются исходные данные."
        )
        if verbose:
            print("Преобразователи не заданы — данные не изменены.")
        return data

    logged_transformers = []

    for index, transformer in enumerate(transformers, start=1):

        @wraps(transformer)
        def logged_transformer(
            values: list[float],
            current_transformer: Transformer = transformer,
            step: int = index,
        ) -> list[float]:
            result = current_transformer(values)

            message = (
                f"Этап {step}: {current_transformer.__name__}; "
                f"до обработки: {len(values)}, "
                f"после обработки: {len(result)}"
            )

            logging.info(message)

            if verbose:
                print(message)
                print(f"Промежуточный результат: {result}")

            return result

        logged_transformers.append(logged_transformer)

    pipeline = WeatherPipeline(logged_transformers)
    return pipeline.process(data)


def analyze_mode(
    data: list[float],
    transformers: list[Transformer],
    verbose: bool = False,
) -> tuple[list[float], str]:
    """Выполняет анализ данных и формирует отчёт."""

    report = WeatherReport(data)

    for transformer in transformers:
        report(transformer)

    result = process_mode(data, transformers, verbose)

    analysis = (
        f"Количество записей: {len(report)}\n"
        f"История преобразований: "
        f"{', '.join(report.history()) or 'нет'}\n"
        f"Отчёт: {report}"
    )

    return result, analysis


def stats_mode(data: list[float]) -> str:
    """Формирует статистику по погодным данным."""

    if not data:
        return (
            "Количество значений: 0\n"
            "Минимум: нет данных\n"
            "Максимум: нет данных\n"
            "Среднее значение: нет данных"
        )

    return (
        f"Количество значений: {len(data)}\n"
        f"Минимум: {min(data)}\n"
        f"Максимум: {max(data)}\n"
        f"Среднее значение: {statistics.mean(data):.2f}"
    )


def write_output_file(file_path: Path, content: str) -> None:
    """Записывает результат в выходной файл."""

    file_path.parent.mkdir(parents=True, exist_ok=True)

    with file_path.open("w", encoding="utf-8") as file:
        file.write(content)


def main() -> int:
    """Главная функция приложения."""

    args = parse_args()
    setup_logging(args.verbose)

    logging.info("Запуск Weather CLI версии %s", __version__)
    logging.info("Аргументы командной строки: %s", vars(args))

    input_path = Path(args.input)
    output_path = Path(args.output)

    # Чтение входного файла.
    try:
        data = read_input_file(input_path)

    except (FileNotFoundError, IsADirectoryError, PermissionError, OSError) as error:
        logging.error("Ошибка чтения входного файла: %s", error)
        print(f"Ошибка чтения: {error}", file=sys.stderr)
        return 1

    except ValueError as error:
        logging.error("Некорректные входные данные: %s", error)
        print(f"Ошибка данных: {error}", file=sys.stderr)
        return 3

    logging.info(
        "Загружен файл: %s (%s значений)",
        input_path,
        len(data),
    )

    if args.verbose:
        print(f"Загружено значений: {len(data)}")

    # Создание преобразователей и обработка данных.
    try:
        transformers = build_transformers(args)

        logging.info("Выбран режим: %s", args.mode)

        if args.mode == "process":
            result = process_mode(data, transformers, args.verbose)
            output = "\n".join(map(str, result))

        elif args.mode == "analyze":
            result, analysis = analyze_mode(
                data,
                transformers,
                args.verbose,
            )
            output = "\n".join(map(str, result)) + "\n\n" + analysis

        else:
            output = stats_mode(data)

    except ValueError as error:
        logging.error("Ошибка обработки данных: %s", error)
        print(f"Ошибка обработки: {error}", file=sys.stderr)
        return 3

    # Запись результата.
    try:
        write_output_file(output_path, output)

    except (PermissionError, OSError) as error:
        logging.error("Ошибка записи выходного файла: %s", error)
        print(f"Ошибка записи: {error}", file=sys.stderr)
        return 2

    logging.info("Результат сохранён: %s", output_path)
    logging.info("Обработка успешно завершена.")

    if args.verbose:
        print("Обработка завершена.")
        print(f"Входной файл: {input_path}")
        print(f"Выходной файл: {output_path}")
        print(f"Режим: {args.mode}")
        print(f"Результат: {output}")
    else:
        print(f"Результат сохранён в {output_path}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
