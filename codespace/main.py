
import pandas as pd
import numpy as np

# Read CSV file
data = pd.read_csv("orders.csv")

# Remove invalid and negative amounts
data["Amount"] = pd.to_numeric(data["Amount"], errors="coerce")
data = data.dropna(subset=["Amount"])
data = data[data["Amount"] >= 0]

# Calculate spending
monthly = data.groupby("Month")["Amount"].sum()
category = data.groupby("Category")["Amount"].sum()

# Menu
while True:
    print("\nCustomer Purchase Pattern Analyzer")
    print("1. Monthly Spending")
    print("2. Order Statistics")
    print("3. Category Share")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        print(monthly)
        print("Total Spending:", monthly.sum())
        print("Best Month:", monthly.idxmax())

        for month, amount in monthly.items():
            print(month, "*" * int(amount / 1000))

    elif choice == "2":
        print("Total Orders:", len(data))
        print("Mean:", np.mean(data["Amount"]))
        print("Median:", np.median(data["Amount"]))

    elif choice == "3":
        print(category)
        print("Percentage Share:")
        print(category / category.sum() * 100)

    elif choice == "4":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")
