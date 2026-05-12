from tracker import list_expenses
from collections import defaultdict
from datetime import datetime

def monthly_summary(year=None, month=None):
    now = datetime.now()
    year = year or now.year
    month = month or now.month
    month_str = f'{year}-{month:02d}'
    expenses = list_expenses(start=f'{month_str}-01', end=f'{month_str}-31')
    total = sum(e['amount'] for e in expenses)
    by_category = defaultdict(float)
    for e in expenses:
        by_category[e['category']] += e['amount']
    return {'month': month_str, 'total': total, 'by_category': dict(by_category), 'count': len(expenses)}

def category_totals(month=None):
    from datetime import datetime
    now = datetime.now()
    month_str = month or f'{now.year}-{now.month:02d}'
    expenses = list_expenses(start=f'{month_str}-01', end=f'{month_str}-31')
    totals = defaultdict(float)
    for e in expenses:
        totals[e['category']] += e['amount']
    return dict(totals)

def yearly_summary(year=None):
    from datetime import datetime
    year = year or datetime.now().year
    expenses = list_expenses(start=f'{year}-01-01', end=f'{year}-12-31')
    total = sum(e['amount'] for e in expenses)
    by_month = defaultdict(float)
    for e in expenses:
        by_month[e['date'][:7]] += e['amount']
    return {'year': year, 'total': total, 'by_month': dict(by_month)}
