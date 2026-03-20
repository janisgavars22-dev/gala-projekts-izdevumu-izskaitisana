
# storage.py
"""
Datu glabāšanas modulis izdevumu izsekotājam.
Šeit tiek glabāti visi izdevumi un veikta pamata datu pārvaldība.
"""

# Izdevumu saraksts (glabājas tikai programmas darbības laikā)
expenses = []

# Iekšējais ID skaitītājs
next_id = 1


def add_expense(date, amount, category, description=""):
    """
    Pievieno jaunu izdevumu sarakstam.
    Funkcija automātiski piešķir unikālu ID.

    :param date: Datums (YYYY-MM-DD)
    :param amount: Summa (float)
    :param category: Kategorija (string)
    :param description: Papildapraksts (neobligāts)
    :return: izveidotais izdevumu ieraksts (dict)
    """
    global next_id

    expense = {
        "id": next_id,
        "date": date,
        "amount": amount,
        "category": category,
        "description": description
    }

    expenses.append(expense)
    next_id += 1

    return expense


def get_all_expenses():
    """
    Atgriež sarakstu ar visiem izdevumiem.

    :return: list of dict
    """
    return expenses


def delete_expense(expense_id):
    """
    Dzēš izdevumu pēc tā ID.

    :param expense_id: izdevuma ID (int)
    :return: True, ja izdevums izdzēsts; False, ja nav atrasts
    """
    for expense in expenses:
        if expense["id"] == expense_id:
            expenses.remove(expense)
            return True

    return False
