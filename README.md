# Calculation Apps

Small Python programs for practising functions, classes and string formatting.

| File | What it does | Status |
|---|---|---|
| `arithmetic_formatter.py` | Lays out addition and subtraction problems vertically | Runs |
| `time_calculator.py` | Adds a duration to a start time, with optional weekday | Runs |
| `polygon_area_calculator.py` | `Rectangle` and `Square` classes: area, perimeter, diagonal, text picture | Classes only |
| `budget_app.py` | Budget categories with deposits, withdrawals, transfers and a spending chart | Known bugs |
| `probability_calculator.py` | Estimates the probability of drawing certain balls from a hat | Known bugs |

## Running

Requires Python 3, with no extra packages.

```bash
python arithmetic_formatter.py
python time_calculator.py
```

The other three files define classes and functions to import, so running them directly prints nothing.

## Known bugs

- `budget_app.py`: printing a category and creating the spending chart both raise errors.
- `probability_calculator.py`: `experiment()` raises an error.
