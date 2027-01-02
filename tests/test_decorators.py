import pytest

from src.decorators import log


def test_log_console_success(capsys: pytest.CaptureFixture) -> None:
    """Тестирует вывод в консоль при успешном выполнении функции."""

    @log()
    def add(x: int, y: int) -> int:
        return x + y

    result = add(1, 2)
    captured = capsys.readouterr()

    assert result == 3
    assert captured.out.strip() == "add ok"


def test_log_console_error(capsys: pytest.CaptureFixture) -> None:
    """Тестирует вывод в консоль при возникновении ошибки."""

    @log()
    def divide(x: int, y: int) -> float:
        return x / y

    with pytest.raises(ZeroDivisionError):
        divide(10, 0)

    captured = capsys.readouterr()
    assert captured.out.strip() == "divide error: division by zero. Inputs: (10, 0), {}"


def test_log_file_success(tmp_path) -> None:
    """Тестирует запись в файл при успешном выполнении функции."""
    log_file = tmp_path / "mylog.txt"

    @log(filename=str(log_file))
    def multiply(x: int, y: int) -> int:
        return x * y

    result = multiply(3, 4)

    assert result == 12
    assert log_file.read_text(encoding="utf-8").strip() == "multiply ok"


def test_log_file_error(tmp_path) -> None:
    """Тестирует запись в файл при возникновении ошибки."""
    log_file = tmp_path / "mylog.txt"

    @log(filename=str(log_file))
    def fail_func(x: int, key: str = "val") -> None:
        raise ValueError("некорректное значение")

    with pytest.raises(ValueError):
        fail_func(5, key="test")

    content = log_file.read_text(encoding="utf-8").strip()
    assert content == "fail_func error: некорректное значение. Inputs: (5,), {'key': 'test'}"
