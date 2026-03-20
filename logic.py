
# logic.py
"""
Biznesa loģikas modulis izdevumu izsekotājam.
Šeit ir datu validācija, filtrēšana un aprēķini.
"""

import datetime
import storage


# -----------------------------
# VALIDĀCIJA
# -----------------------------

def validate_date(date_str):
    """
    Pārbauda vai datums ir formātā YYYY-MM-DD.
    :return: True/False
    """
    try:
        datetime.datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def validate_amount(value):
    """
    Pārbauda vai summa ir skaitlis (float).
    :return: True/False
    """
    try:
        float(value)
        return True
    except ValueError:
        return False


def validate_category(category, allowed=None):
    """
    Pārbauda vai kategorija ir atļauta.
    Ja nav norādīts saraksts, izmanto noklusējuma kategorijas.
    """

    if allowed is None:
        allowed = ["pārtika", "transports", "izklaide",
                   "pakalpojumi", "veselība", "citi"]

    return category in allowed


# -----------------------------
# PAMATA OPERĀCIJAS
# -----------------------------

def add_expense_logic(date, amount, category, description=""):
    """
    Validē lietotāja ievadi un nodod pievienošanu storage modulim.
    :return: (success: bool, message: str)
    """

    # Datums
    if not validate_date(date):
        return False, "Nederīgs datuma formāts! Izmanto YYYY-MM-DD."

    # Summa
    if not validate_amount(amount):
        return False, "Summai jābūt skaitlim."

    # Kategorija
    if not validate_category(category):
        return False, "Nederīga kategorija."

    # Pārveido summu uz float
    amount = float(amount)

    storage.add_expense(date, amount, category, description)
    return True, "Izdevums pievienots veiksmīgi."


def delete_expense_logic(expense_id):
    """
    Dzēš izdevumu pēc ID ar pārbaudi.
    :return: (success: bool, message: str)
    """
    if storage.delete_expense(expense_id):
        return True, "Izdevums izdzēsts."
    else:
        return False, "ID nav atrasts."


# -----------------------------
# FILTRI UN KOPSAVILKUMI
# -----------------------------

def filter_by_category(category):
    """
    Atgriež tikai izdevumus konkrētajā kategorijā.
    """
    expenses = storage.get_all_expenses()
    return [exp for exp in expenses if exp["category"] == category]


def filter_by_month(month):
    """
    Filtrē izdevumus pēc mēneša (1–12).
    """
    month = int(month)
    expenses = storage.get_all_expenses()

    return [
        exp for exp in expenses
        if int(exp["date"].split("-")[1]) == month
    ]


def calculate_monthly_total(month):
    """
    Aprēķina konkrētā mēneša kopējo summu.
    """
    filtered = filter_by_month(month)
    return sum(exp["amount"] for exp in filtered)


def calculate_category_summary():
    """
    Izveido kopsavilkumu pa kategorijām.
    :return: dict {kategorija: summa}
    """
    summary = {}
    expenses = storage.get_all_expenses()

    for exp in expenses:
        cat = exp["category"]
        summary[cat] = summary.get(cat, 0) + exp["amount"]

    return summary
