import datetime
import json
import os

BILL_FILE = "bills.json"

# -------------------------------
# Load & Save Bills
# -------------------------------
def load_bills():
    if os.path.exists(BILL_FILE):
        with open(BILL_FILE, "r") as f:
            return json.load(f)
    return []

def save_bills(bills):
    with open(BILL_FILE, "w") as f:
        json.dump(bills, f, indent=4)

# -------------------------------
# Add a Bill
# -------------------------------
def add_bill():
    title = input("Enter bill name: ")
    amount = float(input("Enter amount: "))
    due_date = input("Enter due date (YYYY-MM-DD): ")

    bill = {
        "title": title,
        "amount": amount,
        "due_date": due_date,
        "status": "unpaid"
    }

    bills = load_bills()
    bills.append(bill)
    save_bills(bills)
    print("✅ Bill added successfully!")

# -------------------------------
# Show Bills
# -------------------------------
def show_bills():
    bills = load_bills()
    if not bills:
        print("No bills found!")
        return

    today = datetime.date.today()

    print("\nYour Bills:")
    for i, bill in enumerate(bills, 1):
        due = datetime.datetime.strptime(bill["due_date"], "%Y-%m-%d").date()
        status = bill["status"]

        if status == "paid":
            tag = "✔ Paid"
        elif due < today:
            tag = "⚠ Overdue"
        elif (due - today).days <= 3:
            tag = "⏰ Due Soon"
        else:
            tag = "Pending"

        print(f"{i}. {bill['title']} - ₹{bill['amount']} - Due: {bill['due_date']} - {tag}")

# -------------------------------
# Mark Bill as Paid
# -------------------------------
def mark_paid():
    bills = load_bills()
    show_bills()
    choice = int(input("\nEnter bill number to mark as paid: "))
    if 1 <= choice <= len(bills):
        bills[choice - 1]["status"] = "paid"
        save_bills(bills)
        print("✅ Bill marked as paid!")
    else:
        print("Invalid choice!")

# -------------------------------
# Main Menu
# -------------------------------
def main():
    while True:
        print("\n--- Bill Reminder ---")
        print("1. Add Bill")
        print("2. Show Bills")
        print("3. Mark Bill as Paid")
        print("4. Exit")

        choice = input("Choose an option: ")
        if choice == "1":
            add_bill()
        elif choice == "2":
            show_bills()
        elif choice == "3":
            mark_paid()
        elif choice == "4":
            print("Goodbye 👋")
            break
        else:
            print("Invalid choice, try again!")

if __name__ == "__main__":
    main()
