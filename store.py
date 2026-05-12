import json
import os
from datetime import datetime

DATA_FILE = os.path.expanduser('~/.expense_tracker.json')

def load():
    if not os.path.exists(DATA_FILE):
        return {'expenses': [], 'budgets': {}, 'income': []}
    with open(DATA_FILE) as f:
        return json.load(f)

def save(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2, default=str)
