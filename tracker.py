"""Трекер витрат: зберігає витрати у JSON-файлі та рахує статистику."""
import json
from collections import defaultdict
from datetime import date, datetime
from pathlib import Path

DATA_FILE = Path("expenses.json")


def load(path=DATA_FILE):
    """Читає список витрат із файлу. Якщо файлу немає, повертає порожній список."""
    if not Path(path).exists():
        return []
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save(expenses, path=DATA_FILE):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(expenses, f, ensure_ascii=False, indent=2)


def add_expense(expenses, amount, category, note="", when=None):
    """Додає витрату. Сума має бути додатною, категорія непорожньою."""
    if amount <= 0:
        raise ValueError("Сума має бути більшою за нуль")
    if not category.strip():
        raise ValueError("Категорія не може бути порожньою")
    expenses.append({
        "date": (when or date.today()).isoformat(),
        "amount": round(float(amount), 2),
        "category": category.strip().lower(),
        "note": note.strip(),
    })
    return expenses


def total(expenses):
    return round(sum(e["amount"] for e in expenses), 2)


def by_category(expenses):
    """Повертає словник {категорія: сума}, відсортований за спаданням."""
    sums = defaultdict(float)
    for e in expenses:
        sums[e["category"]] += e["amount"]
    return dict(sorted(((k, round(v, 2)) for k, v in sums.items()),
                       key=lambda kv: kv[1], reverse=True))


def by_month(expenses, year, month):
    return [e for e in expenses
            if datetime.fromisoformat(e["date"]).year == year
            and datetime.fromisoformat(e["date"]).month == month]


def delete_expense(expenses, index):
    """Видаляє витрату за номером (з 1)."""
    if not 1 <= index <= len(expenses):
        raise IndexError("Немає витрати з таким номером")
    return expenses.pop(index - 1)
