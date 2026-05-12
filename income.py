from store import load, save
from datetime import date
import uuid

def add_income(amount, source, note='', date_str=None):
    if amount <= 0:
        raise ValueError('Amount must be positive')
    data = load()
    income = {
        'id': str(uuid.uuid4())[:8],
        'amount': float(amount),
        'source': source,
        'note': note,
        'date': date_str or str(date.today())
    }
    data['income'].append(income)
    save(data)
    return income

def get_balance(month=None):
    from summary import monthly_summary
    from datetime import datetime
    now = datetime.now()
    month_str = month or f'{now.year}-{now.month:02d}'
    data = load()
    income = sum(i['amount'] for i in data['income'] if i['date'].startswith(month_str))
    expenses = monthly_summary()['total']
    return {'income': income, 'expenses': expenses, 'balance': income - expenses}
