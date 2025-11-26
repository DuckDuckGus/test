# Calculator App

A simple command-line calculator supporting addition, subtraction, multiplication, and division.

## Setup

This project uses Python 3.10+ and `pytest` for testing.

```bash
pip install -r requirements.txt
```

If you prefer not to use the requirements file, you can install `pytest` directly:

```bash
pip install pytest
```

## Usage

From the project root, call the CLI with the operation name followed by two numbers:

```bash
python calculator.py add 2 3
python calculator.py subtract 10 4
python calculator.py multiply 3 5
python calculator.py divide 20 4
```

If you forget the options, you can also view the help text:

```bash
python calculator.py --help
```

## Testing

Execute the test suite with pytest:

```bash
pytest
```
