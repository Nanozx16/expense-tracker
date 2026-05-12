import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')
from summary import monthly_summary, yearly_summary, category_totals

def pie_chart(month=None, output='chart.png'):
    data = category_totals(month)
    if not data:
        print('No data to chart')
        return
    plt.figure(figsize=(8, 6))
    plt.pie(data.values(), labels=data.keys(), autopct='%1.1f%%', startangle=140)
    plt.title(f'Expenses by Category')
    plt.tight_layout()
    plt.savefig(output)
    plt.close()
    print(f'Chart saved to {output}')

def bar_chart(year=None, output='monthly.png'):
    data = yearly_summary(year)
    months = sorted(data['by_month'].keys())
    amounts = [data['by_month'][m] for m in months]
    plt.figure(figsize=(10, 5))
    plt.bar(months, amounts, color='steelblue')
    plt.title(f'Monthly Expenses {data["year"]}')
    plt.xlabel('Month')
    plt.ylabel('Amount')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(output)
    plt.close()
    print(f'Chart saved to {output}')
