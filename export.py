import csv
import json
from tracker import list_expenses, add_expense

def export_csv(output='expenses.csv', **filters):
    expenses = list_expenses(**filters)
    with open(output, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['id', 'date', 'amount', 'category', 'note'])
        writer.writeheader()
        writer.writerows(expenses)
    print(f'Exported {len(expenses)} expenses to {output}')

def import_csv(path):
    imported = 0
    with open(path, newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                add_expense(float(row['amount']), row['category'], row.get('note', ''), row.get('date'))
                imported += 1
            except Exception as e:
                print(f'Skipped row: {e}')
    print(f'Imported {imported} expenses')
