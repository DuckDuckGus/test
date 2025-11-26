"""Simple calculator module with basic operations and a CLI entry point."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from typing import Callable, Iterable, List


@dataclass
class Operation:
    """Represents a binary operation exposed by the calculator."""

    name: str
    func: Callable[[float, float], float]
    help: str


class CalculatorError(Exception):
    """Custom exception for calculator-specific errors."""


class Calculator:
    """Provide basic arithmetic operations."""

    def add(self, a: float, b: float) -> float:
        return a + b

    def subtract(self, a: float, b: float) -> float:
        return a - b

    def multiply(self, a: float, b: float) -> float:
        return a * b

    def divide(self, a: float, b: float) -> float:
        if b == 0:
            raise CalculatorError("Cannot divide by zero.")
        return a / b

    def operations(self) -> List[Operation]:
        return [
            Operation("add", self.add, "Add two numbers"),
            Operation("subtract", self.subtract, "Subtract the second number from the first"),
            Operation("multiply", self.multiply, "Multiply two numbers"),
            Operation("divide", self.divide, "Divide the first number by the second"),
        ]


def parse_args(args: Iterable[str] | None = None) -> argparse.Namespace:
    calc = Calculator()
    parser = argparse.ArgumentParser(description="Simple calculator app")
    subparsers = parser.add_subparsers(dest="operation", required=True)

    for op in calc.operations():
        op_parser = subparsers.add_parser(op.name, help=op.help)
        op_parser.add_argument("a", type=float, help="First number")
        op_parser.add_argument("b", type=float, help="Second number")

    return parser.parse_args(args=args)


def main(argv: Iterable[str] | None = None) -> None:
    args = parse_args(argv)
    calc = Calculator()
    operations = {op.name: op.func for op in calc.operations()}

    operation = operations[args.operation]
    result = operation(args.a, args.b)
    print(result)


if __name__ == "__main__":
    main()
