import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("data.csv")

print("Data:\n", df)

# Total expense
total = df["Amount"].sum()
print("\nTotal Expense:", total)

# Category-wise expense
category_expense = df.groupby("Category")["Amount"].sum()
print("\nCategory-wise Expense:\n", category_expense)

# Bar graph
category_expense.plot(kind='bar')
plt.title("Category-wise Expense")
plt.xlabel("Category")
plt.ylabel("Amount")
plt.show()

# Line graph (daily trend)
df["Date"] = pd.to_datetime(df["Date"])
daily = df.groupby("Date")["Amount"].sum()

daily.plot(kind='line', marker='o')
plt.title("Daily Expense Trend")
plt.xlabel("Date")
plt.ylabel("Amount")
plt.show()


import pandas as pd

def add_expense(date, category, amount):
    new_data = pd.DataFrame([[date, category, amount]],
                            columns=["Date", "Category", "Amount"])

    try:
        old_data = pd.read_csv("data.csv")
        data = pd.concat([old_data, new_data], ignore_index=True)
    except FileNotFoundError:
        data = new_data

    data.to_csv("data.csv", index=False)
    print("Expense added!")

def show_summary():
    data = pd.read_csv("data.csv")

    print("\nTotal Expense:", data["Amount"].sum())
    print("\nCategory Wise Total:")
    print(data.groupby("Category")["Amount"].sum())


import matplotlib.pyplot as plt

def show_graph():
    data = pd.read_csv("data.csv")

    category_expense = data.groupby("Category")["Amount"].sum()

    category_expense.plot(kind='bar')
    plt.title("Category-wise Expense")
    plt.xlabel("Category")
    plt.ylabel("Amount")
    plt.show()

while True:
    print("\n--- Expense Tracker ---")
    print("1. Add Expense")
    print("2. Show Summary")
    print("3. Show Graph")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        date = input("Enter date (YYYY-MM-DD): ")
        category = input("Enter category: ")
        amount = int(input("Enter amount: "))
        add_expense(date, category, amount)

    elif choice == "2":
        show_summary()

    elif choice == "3":
        show_graph()

    elif choice == "4":
        break

    else:
        print("Invalid choice")


        def monthly_report():
    import pandas as pd

    data = pd.read_csv("data.csv")

    data["Date"] = pd.to_datetime(data["Date"])
    data["Month"] = data["Date"].dt.month

    result = data.groupby("Month")["Amount"].sum()

    print("\nMonthly Expense Report:")
    print(result)
