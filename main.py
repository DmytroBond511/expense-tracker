from datetime import date

import tracker

MENU = """
1. Додати витрату
2. Показати всі витрати
3. Підсумок за категоріями
4. Витрати за поточний місяць
5. Видалити витрату
0. Вихід
"""


def ask_amount():
    while True:
        try:
            return float(input("Сума, грн: ").replace(",", "."))
        except ValueError:
            print("Введіть число.")


def show(expenses):
    if not expenses:
        print("Витрат поки немає.")
        return
    for i, e in enumerate(expenses, 1):
        print(f"{i:>3}. {e['date']}  {e['amount']:>9.2f} грн  {e['category']:<12} {e['note']}")
    print(f"Разом: {tracker.total(expenses):.2f} грн")


def main():
    expenses = tracker.load()
    while True:
        print(MENU)
        choice = input("Оберіть пункт: ").strip()
        try:
            if choice == "1":
                amount = ask_amount()
                category = input("Категорія (їжа, транспорт...): ")
                note = input("Коментар: ")
                tracker.add_expense(expenses, amount, category, note)
                tracker.save(expenses)
                print("Збережено.")
            elif choice == "2":
                show(expenses)
            elif choice == "3":
                for cat, s in tracker.by_category(expenses).items():
                    print(f"{cat:<14}{s:>10.2f} грн")
            elif choice == "4":
                today = date.today()
                show(tracker.by_month(expenses, today.year, today.month))
            elif choice == "5":
                show(expenses)
                n = int(input("Номер витрати: "))
                tracker.delete_expense(expenses, n)
                tracker.save(expenses)
                print("Видалено.")
            elif choice == "0":
                break
            else:
                print("Невідомий пункт меню.")
        except (ValueError, IndexError) as err:
            print("Помилка:", err)


if __name__ == "__main__":
    main()
