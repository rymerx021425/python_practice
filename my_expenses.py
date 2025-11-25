import matplotlib.pyplot as plt

categories = ["Budget", "Transportation", "Wants", "Grocery", "Loans", "Savings"]
amount = [800, 500, 600, 3000, 4000, 3500]

def autopct_format(values):
    def inner(pct):
        total = sum(values)
        absolute = int(round(pct * total / 100.0))
        return f"{pct:.1f}%\n({absolute})"
    return inner

plt.pie(amount,
        labels=categories,
        autopct=autopct_format(amount),
        startangle=140)

plt.title("My Weekly Budget", color='magenta', fontweight='bold')
plt.show()
