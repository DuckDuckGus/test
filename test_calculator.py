import subprocess
import sys

import pytest

from calculator import Calculator, CalculatorError, main


@pytest.fixture
def calc():
    return Calculator()


def test_add(calc):
    assert calc.add(2, 3) == 5


def test_subtract(calc):
    assert calc.subtract(10, 4) == 6


def test_multiply(calc):
    assert calc.multiply(3, 5) == 15


def test_divide(calc):
    assert calc.divide(20, 4) == 5


def test_divide_by_zero(calc):
    with pytest.raises(CalculatorError):
        calc.divide(1, 0)


def test_main_outputs_result(tmp_path):
    process = subprocess.run(
        [sys.executable, "calculator.py", "add", "2", "3"],
        capture_output=True,
        text=True,
        check=True,
    )
    assert process.stdout.strip() == "5.0"
