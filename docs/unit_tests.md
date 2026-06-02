# Unit Tests

The project uses Python's built-in `unittest` framework, so no external test
dependency is required.

## Test Command

Run all unit tests from the project root:

```powershell
python -m unittest discover -s tests
```

## Test Coverage

The test suite validates the calculator functions in `src/calculator.py`.

| Test case | Purpose |
| --- | --- |
| `test_add_returns_sum` | Verifies integer, negative-number, and decimal addition. |
| `test_subtract_returns_difference` | Verifies integer, negative-number, and decimal subtraction. |
| `test_multiply_returns_product` | Verifies integer, negative-number, and decimal multiplication. |
| `test_divide_returns_quotient` | Verifies integer, negative-number, and decimal division. |
| `test_divide_by_zero_raises_error` | Verifies division by zero raises `ZeroDivisionError` with the expected message. |

## Current Result

The suite currently contains 5 tests and should pass with:

```text
OK
```
