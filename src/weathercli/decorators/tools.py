from functools import wraps
from typing import Callable, Any


def log_calls(func: Callable) -> Callable:
    """Выводит имя функции, переданные аргументы и результат её выполнения."""

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print("Имя функции:", func.__name__)
        print("Аргументы:", args, kwargs)

        result = func(*args, **kwargs)

        print("Результат:", result)
        return result

    return wrapper


def count_calls(func: Callable) -> Callable:
    """Подсчитывает количество вызовов декорированной функции."""

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        wrapper.call_count += 1

        return func(*args, **kwargs)

    wrapper.call_count = 0

    return wrapper


def retry(times= 3) -> Callable:
    """Повторяет выполнение функции заданное количество раз,
        если во время выполнения возникает исключение."""

    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            for attempt in range(times):
                try:
                    return func(*args, **kwargs)

                except Exception:
                    if attempt == times - 1:
                        raise

        return wrapper

    return decorator