
# export.py
"""
CSV eksporta modulis izdevumu izsekotāja programmai.
Saglabā visus izdevumus failā izmantojot Python csv moduli.
"""

import csv
import storage


def export_to_csv(filename="expenses.csv"):
    """
    Eksportē visus izdevumus CSV failā.

    :param filename: Faila nosaukums (pēc izvēles).
    :return: (success: bool, message: str)
    """

    expenses = storage.get_all_expenses()

    if not expenses:
        return False, "Nav datu, ko eksportēt."

    try:
        with open(filename, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            # Galvenes
            writer.writerow(["id", "date", "amount", "category", "description"])

            # Dati
            for exp in expenses:
                writer.writerow([
                    exp["id"],
                    exp["date"],
                    exp["amount"],
                    exp["category"],
                    exp["description"]
                ])

        return True, f"Dati veiksmīgi eksportēti uz '{filename}'."

    except Exception as e:
        return False, f"Kļūda eksportējot datus: {e}"

