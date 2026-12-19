
"""Настройка логирования проекта."""

import logging
from pathlib import Path


def setup_logging(log_file: Path, verbose: bool = False) -> logging.Logger:
    """Настраивает логирование в консоль и файл.

    Args:
        log_file: путь к файлу журнала.
        verbose: если True, включает DEBUG в консоли.

    Returns:
        Настроенный логгер.
    """
    logger = logging.getLogger("weathercli")
    logger.setLevel(logging.DEBUG)

    # Уровень сообщений для консоли.
    console_level = logging.DEBUG if verbose else logging.INFO

    formatter = logging.Formatter(
        "[%(asctime)s] [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    # Вывод в консоль.
    console_handler = logging.StreamHandler()
    console_handler.setLevel(console_level)
    console_handler.setFormatter(formatter)

    # Запись в файл.
    log_file.parent.mkdir(parents=True, exist_ok=True)

    file_handler = logging.FileHandler(
        log_file,
        mode="a",
        encoding="utf-8"
    )
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)

    logger.handlers.clear()
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)
    logger.propagate = False

    return logger
