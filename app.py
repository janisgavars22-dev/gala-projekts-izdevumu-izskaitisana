
from export import export_to_csv
import logic
import storage


def print_menu():
    print("\n=== IZDEVUMU IZSEKOTĀJS ===")
    print("1. Pievienot izdevumu")
    print("2. Parādīt visus izdevumus")
    print("3. Filtrēt izdevumus pēc kategorijas")
    print("4. Filtrēt izdevumus pēc mēneša")
    print("5. Dzēst izdevumu")
    print("6. Kopsavilkums pa kategorijām")
    print("7. Mēneša izdevumu summa")
    print("8. Eksportēt izdevumus uz CSV")
    print("0. Iziet")
    print("===========================\n")


def show_expenses(expenses):
    if not expenses:
        print("Nav neviena izdevuma.")
        return

    for exp in expenses:
        print(f"ID: {exp['id']} | {exp['date']} | {exp['amount']} € | "
              f"{exp['category']} | {exp['description']}")


def main():
    while True:
        print_menu()
        choice = input("Ievadi izvēli: ")

        if choice == "1":
            date = input("Datums (YYYY-MM-DD): ")
            amount = input("Summa: ")
            category = input("Kategorija: ")
            description = input("Apraksts (neobligāts): ")

            success, msg = logic.add_expense_logic(date, amount, category, description)
            print(msg)

        elif choice == "2":
            expenses = storage.get_all_expenses()
            show_expenses(expenses)

        elif choice == "3":
            category = input("Kategorija: ")
            filtered = logic.filter_by_category(category)
            show_expenses(filtered)

        elif choice == "4":
            month = input("Mēnesis (1-12): ")
            filtered = logic.filter_by_month(month)
            show_expenses(filtered)

        elif choice == "5":
            exp_id = input("Ievadi ID ko dzēst: ")

            if exp_id.isdigit():
                ok, msg = logic.delete_expense_logic(int(exp_id))
                print(msg)
            else:
                print("ID jābūt skaitlim.")

        elif choice == "6":
            summary = logic.calculate_category_summary()
            print("\nKOPSAVILKUMS:")
            for cat, total in summary.items():
                print(f"{cat}: {total} €")

        elif choice == "7":
            month = input("Ievadi mēnesi (1-12): ")
            total = logic.calculate_monthly_total(month)
            print(f"{month}. mēneša izdevumu kopējā summa: {total} €")

        elif choice == "8":
            filename = input("Faila nosaukums (Enter = expenses.csv): ")
            if filename.strip() == "":
                filename = "expenses.csv"

            success, msg = export_to_csv(filename)
            print(msg)

        elif choice == "0":
            print("Programma tiek aizvērta. Uz redzēšanos!")
            break

        else:
            print("Nepareiza izvēle. Mēģini vēlreiz.")


if __name__ == "__main__":
    main()

