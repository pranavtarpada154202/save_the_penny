import pandas as pd
import matplotlib.pyplot as plt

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
                print("Please enter a valid number.")

        self.load_expenses()

    # Load expenses from CSV
    def load_expenses(self):
        try:
            df = pd.read_csv(CSV_FILE)

            required_columns = ["date", "amount", "category", "note"]

            if not all(col in df.columns for col in required_columns):
                print("Invalid CSV file structure.")
                return

            df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
            df = df.dropna(subset=["amount"])
            df = df[df["amount"] > 0]
            df = df[df["category"].isin(CATEGORIES)]

            self.expenses = df[required_columns].to_dict("records")

            print("Previous expenses loaded successfully!")

        except FileNotFoundError:
            print("No previous expense file found. Starting fresh.")

        except pd.errors.EmptyDataError:
            print("Expense file is empty. Starting fresh.")

        except (pd.errors.ParserError, OSError) as error:
            print("Error loading expenses:", error)

    # Save expenses to CSV
    def save_expenses(self):
        try:
            df = pd.DataFrame(
                self.expenses,
                columns=["date", "amount", "category", "note"]
            )

            df.to_csv(CSV_FILE, index=False)
            print("Expenses saved successfully!")

        except OSError as error:
            print("Error saving expenses:", error)

    # Add a new expense
    def add_expense(self):
        try:
            amount = float(input("Enter amount: "))

            if amount <= 0:
                print("Amount must be greater than zero.")
                return

        except ValueError:
            print("Invalid amount.")
            return

        print("Available categories:", CATEGORIES)

        category = input("Enter category: ").strip().title()

        if category not in CATEGORIES:
            print("Invalid category. Please try again.")
            return

        note = input("Enter note: ").strip()

        expense = {
            "date": str(date.today()),
            "amount": amount,
            "category": category,
            "note": note
        }

        self.expenses.append(expense)

        print("Expense added successfully!")

        self.save_expenses()

    # Display all expenses
    def show_expenses(self):
        if not self.expenses:
            print("No expenses recorded yet.")
            return

        df = pd.DataFrame(self.expenses)

        print("\n========== ALL EXPENSES ==========")
        print(df.to_string(index=False))
        print("==================================")

    # Calculate total and remaining budget
    def summary(self):
        total = sum(float(e["amount"]) for e in self.expenses)

        remaining = self.budget - total
        percentage = (total / self.budget) * 100

        print("\n========== MONTHLY SUMMARY ==========")
        print(f"Monthly budget : {self.budget:.2f}")
        print(f"Total spent    : {total:.2f}")
        print(f"Money left     : {remaining:.2f}")
        print(f"Budget used    : {percentage:.2f}%")
        print("=====================================")

    # Display Piggy's mood
    def show_mood(self):
        total = sum(float(e["amount"]) for e in self.expenses)

        percentage = (total / self.budget) * 100

        mood, message = get_piggy_mood(percentage)

        print("\n========== PIGGY'S MOOD ==========")
        print(f"🐷 Piggy is {mood}!")
        print(message)
        print("=================================")

    # Display earned badges
    def show_badges(self):
        total = sum(float(e["amount"]) for e in self.expenses)

        percentage = (total / self.budget) * 100

        badges = get_badges(self.expenses, percentage)

        print("\n========== MY BADGES ==========")

        if badges:
            for badge in badges:
                print("🏅", badge)
        else:
            print("No badges earned yet.")

        print("================================")

    # Generate category-wise pie chart
    def show_pie_chart(self):
        if not self.expenses:
            print("No expenses available to generate chart.")
            return

        df = pd.DataFrame(self.expenses)

        category_totals = df.groupby("category")["amount"].sum()

        if category_totals.empty:
            print("No valid expense data available.")
            return

        plt.figure(figsize=(8, 6))

        plt.pie(
            category_totals,
            labels=category_totals.index,
            autopct="%1.1f%%",
            startangle=90
        )

        plt.title("Monthly Expense Distribution")
        plt.axis("equal")
        plt.tight_layout()
        plt.show()

    # Main menu
    def menu(self):
        while True:

            print("\n========== SAVE THE PIGGY ==========")
            print("1. Add expense")
            print("2. Show expenses")
            print("3. Summary")
            print("4. Piggy's mood")
            print("5. My badges")
            print("6. Pie chart")
            print("0. Save and exit")
            print("====================================")

            choice = input("Enter your choice: ").strip()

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
                self.show_pie_chart()

            elif choice == "0":
                self.save_expenses()
                print("Thanks for using SAVE THE PIGGY!")
                break

            else:
                print("Invalid choice. Please select again.")


# Main program execution
if __name__ == "__main__":
    tracker = ExpenseTracker()
    tracker.menu()
