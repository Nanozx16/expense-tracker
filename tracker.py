from store import load, save
from datetime import date
import uuid

def add_expense(amount, category, note='', date_str=None):
    if amount <= 0:
        raise ValueError('Amount must be positive')
    data = load()
    expense = {
        'id': str(uuid.uuid4())[:8],
        'amount': float(amount),
        'category': category.lower().strip(),
        'note': note,
        'date': date_str or str(date.today()),
        'created_at': str(date.today())
    }
    data['expenses'].append(expense)
    save(data)
    return expense

def list_expenses(category=None, start=None, end=None):
    data = load()
    expenses = data['expenses']
    if category:
        expenses = [e for e in expenses if e['category'] == category.lower()]
    if start:
        expenses = [e for e in expenses if e['date'] >= start]
    if end:
        expenses = [e for e in expenses if e['date'] <= end]
    return sorted(expenses, key=lambda x: x['date'], reverse=True)

def delete_expense(expense_id):
    data = load()
    before = len(data['expenses'])
    data['expenses'] = [e for e in data['expenses'] if e['id'] != expense_id]
    if len(data['expenses']) == before:
        raise ValueError(f'Expense {expense_id} not found')
    save(data)

def edit_expense(expense_id, **kwargs):
    data = load()
    for e in data['expenses']:
        if e['id'] == expense_id:
            for k, v in kwargs.items():
                if v is not None:
                    e[k] = v
            save(data)
            return e
    raise ValueError(f'Expense {expense_id} not found')
