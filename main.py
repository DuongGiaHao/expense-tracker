import json
import sys
import os
from datetime import datetime

FILE = "data.json"

# Load data from the JSON file
def load_data():
    if not os.path.exists(FILE):
        return []
    try:
        with open(FILE, "r") as f:
            data = json.load(f)
            if isinstance(data, list):
                return data
            else:
                return []
    except:
        return []


def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

#Add a new entry to the data
def add_expense(description, amount):
    data = load_data()

    new_id = 1 if not data else data[-1]["id"] + 1
    today = datetime.now().strftime("%Y-%m-%d")

    expense = {
        "id": new_id,
        "description": description,
        "amount": amount,
        "date": today
    }

    data.append(expense)
    save_data(data)

    print(f"Added (ID: {new_id})")

#List all entries in the data
def list_expenses():
    data = load_data()

    print("ID  Date       Description  Amount")
    for e in data:
        print(f'{e["id"]}   {e["date"]}   {e["description"]}   ${e["amount"]}')

#Delete an entry by ID
def delete_expense(expense_id):
    data = load_data()
    new_data = [e for e in data if e["id"] != expense_id]

    save_data(new_data)
    print("Deleted")

#Upload an entry by ID
def update_expense(expense_id, description, amount):
    data = load_data()

    for e in data:
        if e["id"] == expense_id:
            e["description"] = description
            e["amount"] = amount
            save_data(data)
            print("Updated")
            return

    print("Not found")

#Summarize total expensesdef summarize_expenses():
def summary(month=None):
    data = load_data()

    total = 0

    for e in data:
        if month:
            m = int(e["date"].split("-")[1])
            if m != month:
                continue
        total += e["amount"]

    if month:
        print(f"Total for month {month}: ${total}")
    else:
        print(f"Total: ${total}")

#CLI interface
def main():
    args = sys.argv

    if len(args) < 2:
        print("No command")
        return

    cmd = args[1]

    if cmd == "add":
        desc = args[3]
        amount = float(args[5])
        add_expense(desc, amount)

    elif cmd == "list":
        list_expenses()

    elif cmd == "delete":
        delete_expense(int(args[3]))

    elif cmd == "update":
        update_expense(int(args[3]), args[5], float(args[7]))

    elif cmd == "summary":
        if "--month" in args:
            month = int(args[3])
            summary(month)
        else:
            summary()

    else:
        print("Unknown command")


if __name__ == "__main__":
    main()