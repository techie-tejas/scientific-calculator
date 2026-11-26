# scientific-calculator

A scientific calculator in Python.

Evaluate arithmetic expressions and use common scientific functions:
`sin`, `cos`, `tan`, `log`, `log10`, `log2`, `sqrt`, `exp`, `abs`, and
the constants `pi`, `e`, and `tau`. Calculations are saved to a local
history database, can be searched, and can be exported to a file.
Saved sessions can also be restored.

## Usage

```bash
python calculator.py
```

```
> 2 + 3 * 4
14
> sqrt(16) + sin(pi / 2)
5.0
```

Or from Python:

```python
from calculator import evaluate_expression, search_history

evaluate_expression("2 + 3 * 4")   # 14
search_history("sqrt")             # saved expressions containing 'sqrt'
```

## Files

- `calculator.py` — calculator, history, search, export, and session restore
- `test_calculator.py` — basic tests

## Version

1.0.0

## License

MIT
