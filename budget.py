from store import load, save

def set_budget(category, amount):
    if amount <= 0:
        raise ValueError('Budget must be positive')
    data = load()
    data['budgets'][category.lower()] = float(amount)
    save(data)

def get_budget(category):
    data = load()
    return data['budgets'].get(category.lower())

def check_budget_alerts(month=None):
    from summary import category_totals
    data = load()
    alerts = []
    totals = category_totals(month)
    for category, budget in data['budgets'].items():
        spent = totals.get(category, 0)
        pct = (spent / budget) * 100
        if pct >= 100:
            alerts.append({'category': category, 'budget': budget, 'spent': spent, 'status': 'OVER'})
        elif pct >= 80:
            alerts.append({'category': category, 'budget': budget, 'spent': spent, 'status': 'WARNING'})
    return alerts
