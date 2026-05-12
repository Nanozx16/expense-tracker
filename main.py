import argparse
from colorama import Fore, Style, init
from tabulate import tabulate
from tracker import add_expense, list_expenses, delete_expense, edit_expense
from budget import set_budget, check_budget_alerts
from summary import monthly_summary
from charts import pie_chart, bar_chart
from export import export_csv, import_csv
from income import add_income, get_balance

init(autoreset=True)

def print_expenses(expenses):
    if not expenses:
        print(Fore.YELLOW + 'No expenses found.')
        return
    rows = [[e['id'], e['date'], f"", e['category'], e['note']] for e in expenses]
    print(tabulate(rows, headers=['ID', 'Date', 'Amount', 'Category', 'Note'], tablefmt='rounded_outline'))

def main():
    parser = argparse.ArgumentParser(description='Expense Tracker')
    sub = parser.add_subparsers(dest='command')

    add_p = sub.add_parser('add', help='Add expense')
    add_p.add_argument('amount', type=float)
    add_p.add_argument('category')
    add_p.add_argument('--note', default='')
    add_p.add_argument('--date')

    list_p = sub.add_parser('list', help='List expenses')
    list_p.add_argument('--category')
    list_p.add_argument('--start')
    list_p.add_argument('--end')

    del_p = sub.add_parser('delete', help='Delete expense')
    del_p.add_argument('id')

    sub.add_parser('summary', help='Monthly summary')
    sub.add_parser('balance', help='Show balance')
    sub.add_parser('alerts', help='Check budget alerts')

    budget_p = sub.add_parser('budget', help='Set budget')
    budget_p.add_argument('category')
    budget_p.add_argument('amount', type=float)

    chart_p = sub.add_parser('chart', help='Generate chart')
    chart_p.add_argument('--type', choices=['pie', 'bar'], default='pie')

    export_p = sub.add_parser('export', help='Export to CSV')
    export_p.add_argument('--output', default='expenses.csv')

    import_p = sub.add_parser('import', help='Import from CSV')
    import_p.add_argument('file')

    args = parser.parse_args()

    if args.command == 'add':
        e = add_expense(args.amount, args.category, args.note, args.date)
        print(Fore.GREEN + f'Added expense [{e["id"]}]:  in {e["category"]}')
    elif args.command == 'list':
        print_expenses(list_expenses(args.category, args.start, args.end))
    elif args.command == 'delete':
        delete_expense(args.id)
        print(Fore.RED + f'Deleted expense {args.id}')
    elif args.command == 'summary':
        s = monthly_summary()
        print(Fore.CYAN + f'\nSummary for {s["month"]}')
        print(f'Total:  ({s["count"]} expenses)')
        for cat, amt in s['by_category'].items():
            print(f'  {cat}: ')
    elif args.command == 'balance':
        b = get_balance()
        color = Fore.GREEN if b['balance'] >= 0 else Fore.RED
        print(f'Income:   ')
        print(f'Expenses: ')
        print(color + f'Balance:  ')
    elif args.command == 'alerts':
        alerts = check_budget_alerts()
        if not alerts:
            print(Fore.GREEN + 'All budgets are on track!')
        for a in alerts:
            color = Fore.RED if a['status'] == 'OVER' else Fore.YELLOW
            print(color + f'{a["category"]}:  /  [{a["status"]}]')
    elif args.command == 'budget':
        set_budget(args.category, args.amount)
        print(Fore.GREEN + f'Budget set: {args.category} = ')
    elif args.command == 'chart':
        if args.type == 'pie':
            pie_chart()
        else:
            bar_chart()
    elif args.command == 'export':
        export_csv(args.output)
    elif args.command == 'import':
        import_csv(args.file)
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
