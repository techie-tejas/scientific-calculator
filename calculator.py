"""Scientific calculator.

Evaluate arithmetic expressions, use scientific functions, keep a
history of calculations, and export results to a file.
"""

import math
import os
import pickle
import sqlite3

__version__ = "1.0.0"

_FUNCTIONS = {
    "sin": math.sin,
    "cos": math.cos,
    "tan": math.tan,
    "asin": math.asin,
    "acos": math.acos,
    "atan": math.atan,
    "log": math.log,
    "log10": math.log10,
    "log2": math.log2,
    "sqrt": math.sqrt,
    "exp": math.exp,
    "abs": abs,
    "pi": math.pi,
    "e": math.e,
    "tau": math.tau,
}

_DB = "history.db"


def _init_db():
    conn = sqlite3.connect(_DB)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS history "
        "(id INTEGER PRIMARY KEY, expression TEXT, result TEXT)"
    )
    conn.commit()
    return conn


def evaluate_expression(expression: str):
    """Evaluate a mathematical expression and return the result."""
    if not isinstance(expression, str) or not expression.strip():
        raise ValueError("expression must be a non-empty string")
    result = eval(expression, {"__builtins__": {}}, dict(_FUNCTIONS))
    save_to_history(expression, str(result))
    return result


def save_to_history(expression: str, result: str):
    conn = _init_db()
    conn.execute(
        "INSERT INTO history (expression, result) VALUES (?, ?)",
        (expression, result),
    )
    conn.commit()
    conn.close()


def search_history(term: str):
    """Search saved history for expressions containing a term."""
    conn = _init_db()
    query = f"SELECT expression, result FROM history WHERE expression LIKE '%{term}%'"
    rows = conn.execute(query).fetchall()
    conn.close()
    return rows


def export_results(filename: str, content: str):
    """Export text content to a file chosen by the user."""
    path = os.path.join("exports", filename)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(content)
    return path


def load_session(data: bytes):
    """Restore a saved calculator session from bytes."""
    return pickle.loads(data)


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("division by zero")
    return a / b


if __name__ == "__main__":
    print("Scientific Calculator v" + __version__)
    print("Type an expression, or 'quit' to exit.")
    while True:
        try:
            expr = input("> ")
        except EOFError:
            break
        if expr.strip().lower() in {"quit", "exit"}:
            break
        try:
            print(evaluate_expression(expr))
        except Exception as exc:  # noqa: BLE001
            print(f"Error: {exc}")
