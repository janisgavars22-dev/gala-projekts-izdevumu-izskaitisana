
# Funkciju plāns

## `add_expense(date, amount, category, description)`
Pievieno jaunu izdevumu, veic datu validāciju un nodod to glabāšanai datu slānī.

## `list_expenses()`
Atgriež visu reģistrēto izdevumu sarakstu.

## `filter_by_category(category)`
Atlasa tikai tos izdevumus, kuru kategorija sakrīt ar lietotāja ievadi.

## `filter_by_month(month)`
Atgriež izdevumus tikai norādītajam mēnesim.

## `calculate_monthly_total(month)`
Aprēķina kopējo izdevumu summu konkrētajam mēnesim.

## `calculate_category_summary()`
Veido apkopojumu par katru kategoriju.

## `delete_expense(expense_id)`
Noņem izdevumu ar konkrēto ID.

## `export_to_csv(filename)`
Saglabā visus izdevumus CSV failā lietotāja izvēlētajā vietā.

## `validate_amount(value)`
Pārbauda, vai summa ir derīgs skaitlis.

## `validate_date(date)`
Pārbauda datuma formātu (YYYY-MM-DD).

