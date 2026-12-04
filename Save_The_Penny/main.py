
import pandas as pd
from datetime import date
from piggy_utils import get_piggy_mood, get_badges


CATEGORIES = ("Food", "Travel", "Study", "Fun", "Other")
CSV_FILE = "expenses.csv"


class ExpenseTracker:

    def __init__(self):
        self.expenses = []

        while True:
            try:
                self.budget = float(input("Enter monthly budget: "))

                if self.budget > 0:
                    break

                print("Budget must be greater than zero.")

            except ValueError:
                print("Please enter a valid amount.")

        self.load_expenses()

    def load_expenses(self):
        try:
            df = pd.read_csv(CSV_FILE)
            self.expenses = df.to_dict("records")
            print("Previous expenses loaded successfully!")

        except FileNotFoundError:
            print("No previous expense file found. Starting fresh.")

        except pd.errors.EmptyDataError:
            print("Expense file is empty. Starting fresh.")

        except (ValueError, KeyError) as error:
            print("Could not load expenses:", error)

    def save_expenses(self):
        df = pd.DataFrame(
            self.expenses,
            columns=["date", "amount", "category", "note"]
        )

        df.to_csv(CSV_FILE, index=False)
        print("Expenses saved successfully!")

    def add_expense(self):
        try:
            amount = float(input("Enter amount: "))

            if amount <= 0:
                print("Amount must be greater than zero.")
                return

        except ValueError:
            print("Invalid amount.")
            return

        print("Categories:", CATEGORIES)
        category = input("Enter category: ").strip().title()

        if category not in CATEGORIES:
            print("Invalid category.")
            return

        note = input("Enter note: ")

        expense = {
            "date": str(date.today()),
            "amount": amount,
            "category": category,
            "note": note
        }

        self.expenses.append(expense)
        print("Expense added successfully!")

    def show_expenses(self):
        if not self.expenses:
            print("No expenses recorded yet.")
            return

        for expense in self.expenses:
            print(expense)

    def summary(self):
        total = sum(float(e["amount"]) for e in self.expenses)
        left = self.budget - total
        percentage = (total / self.budget) * 100

        print("\nTotal spent:", total)
        print("Money left:", left)
        print("Budget used:", round(percentage, 2), "%")

    def show_mood(self):
        total = sum(float(e["amount"]) for e in self.expenses)
        percentage = (total / self.budget) * 100

        mood, message = get_piggy_mood(percentage)
        print(f"Piggy is {mood}: {message}")

    def show_badges(self):
        total = sum(float(e["amount"]) for e in self.expenses)
        percentage = (total / self.budget) * 100

        badges = get_badges(self.expenses, percentage)

        print("Badges:", ", ".join(badges) if badges else "None")

    def menu(self):
        while True:
            print("\n===== SAVE THE PIGGY =====")
            print("1. Add expense")
            print("2. Show expenses")
            print("3. Summary")
            print("4. Piggy's mood")
            print("5. My badges")
            print("6. Pie chart")
            print("0. Save and exit")

            choice = input("\nEnter your choice: ")

            if choice == "1":
                self.add_expense()

            elif choice == "2":
                self.show_expenses()

            elif choice == "3":
                self.summary()

            elif choice == "4":
                self.show_mood()

            elif choice == "5":
                self.show_badges()

            elif choice == "6":
                print("Pie chart coming soon!")

            elif choice == "0":
                self.save_expenses()
                print("Thanks for using Save the Piggy!")
                break

            else:
                print("Invalid choice. Try again.")


tracker = ExpenseTracker()
tracker.menu()
