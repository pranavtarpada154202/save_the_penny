# save_the_penny

# 🐷 Save the Penny – Personal Expense Tracker

A Python-based personal expense tracking application that helps users manage their monthly budget, monitor spending habits, and save money with the help of a virtual pet named **Piggy**.

Piggy's mood changes according to the percentage of your monthly budget spent, making expense tracking more interactive and enjoyable.

---

## 📌 Project Overview

Managing pocket money can be difficult when expenses are not properly tracked. **Save the Penny** solves this problem by providing a simple, menu-driven expense tracker.

Users can record daily expenses, monitor their remaining balance, view spending statistics, earn achievement badges, and visualize their expenses through pie charts.

---

## ✨ Features

- **Monthly Budget:** Set your monthly spending budget.
- **Add Expenses:** Record expenses with amount, category, note, and automatic date.
- **View Expenses:** Display all recorded transactions.
- **Expense Summary:** Calculate total spending, remaining balance, and budget utilization.
- **Virtual Pet – Piggy:** Piggy changes mood according to your spending.
- **Achievement Badges:** Earn badges based on your expense-recording activity.
- **Pie Chart:** Visualize category-wise spending.
- **CSV Storage:** Save and load expense records automatically.
- **Input Validation:** Handle invalid amounts, categories, and missing files.

---

## 🐽 Meet Piggy

Piggy monitors your spending and changes its mood according to your budget usage.

| Budget Used | Piggy's Mood | Message |
|---|---|---|
| Below 50% | 😊 Happy | Great going! |
| 50% to below 80% | 😐 Okay | Keep an eye on it. |
| 80% to 100% | 😟 Worried | Slow down! |
| Above 100% | 💸 Broke | Piggy is empty! |

---

## 🏆 Achievement Badges

Users can unlock three achievements:

| Badge | How to Earn |
|---|---|
| First Step | Add your first expense |
| Record Keeper | Add 10 expenses |
| Smart Saver | Record 10 or more expenses while using less than 80% of the budget |

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Object-Oriented Programming | Organizing the application |
| Pandas | Reading, processing, and saving CSV data |
| Matplotlib | Generating pie charts |
| Datetime | Automatically recording expense dates |
| CSV | Persistent expense storage |

### Python Concepts Implemented

- Classes and Objects
- Lists and Dictionaries
- Tuples
- Functions and Modules
- Loops and Conditional Statements
- Exception Handling
- File Handling
- Data Visualization

---

## 📂 Project Structure

```text
Save_The_Penny/
│
├── main.py
├── piggy_utils.py
├── expenses.csv
└── README.md
```

**File Description:**

- `main.py` – Main application containing the ExpenseTracker class, menu, expense management, CSV operations, and pie chart.
- `piggy_utils.py` – Contains utility functions for Piggy's mood and achievement badges.
- `expenses.csv` – Stores expense records.
- `README.md` – Project documentation.

---

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
```

### 2. Navigate to the Project Folder

```bash
cd Save_The_Penny
```

### 3. Install Required Libraries

```bash
pip install pandas matplotlib
```

### 4. Run the Application

```bash
python main.py
```

---

## 📋 Application Menu

```text
========== SAVE THE PIGGY ==========

1. Add expense
2. Show expenses
3. Summary
4. Piggy's mood
5. My badges
6. Pie chart
0. Save and exit

====================================
```

---

## 📊 Expense Categories

The application supports five predefined categories:

1. Food
2. Travel
3. Study
4. Fun
5. Other

Expenses are grouped by category to generate a pie chart showing the distribution of spending.

---

## 💾 Data Storage

The application uses a CSV file to store expense information.

Each expense contains:

- Date
- Amount
- Category
- Note

Pandas handles reading and writing the CSV file, allowing previously recorded expenses to be loaded when the application starts.

The project assumes one CSV file represents one month.

---

## 📸 Screenshots

Add your application screenshots in this section.

Suggested screenshots:

1. Main menu
2. Adding an expense
3. Expense summary
4. Piggy's mood
5. Achievement badges
6. Category-wise pie chart
7. CSV file containing saved expenses

---

## 🎯 Learning Outcomes

Through this project, we demonstrate practical applications of Python programming concepts, including object-oriented programming, modular code organization, data processing, file handling, exception handling, and data visualization.

The project also demonstrates how programming can be used to solve everyday financial management problems.

---

## 👨‍💻 Project Information

**Project Name:** Save the Penny – Personal Expense Tracker

**Project Type:** Python Mini Project

**Language:** Python

**Domain:** Personal Finance Management

---

*Save smart. Spend wisely. Keep Piggy happy! 🐷💰*
