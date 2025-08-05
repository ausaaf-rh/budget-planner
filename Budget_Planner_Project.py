import tkinter as tk
from tkinter import messagebox
import openpyxl
import matplotlib.pyplot as plt

class BudgetManager:
    def __init__(self):
        self.transactions = []

    def add_income(self, amount, description="Income", month="January"):
        self.transactions.append({
            "type": "Income",
            "amount": amount,
            "description": description,
            "month": month
        })
        messagebox.showinfo(
            "Income Added",
            f"Income Added: {description} for {month}: +${amount}")
        self.export_to_excel()

    def add_expense(self,
                    amount,
                    category,
                    description="Expense",
                    month="January"):
        self.transactions.append({
            "type": "Expense",
            "amount": -amount,
            "category": category,
            "description": description,
            "month": month
        })
        messagebox.showinfo(
            "Expense Added",
            f"Expense Added: {description} ({category}) for {month}: -${amount}"
        )
        self.export_to_excel()

    def view_balance(self, month=None):
        if month:
            balance = sum([
                t['amount'] for t in self.transactions if t['month'] == month
            ])
        else:
            balance = sum([t['amount'] for t in self.transactions])
        messagebox.showinfo("Current Balance", f"Current Balance: ${balance}")
        return balance

    def show_summary(self, month):
        month_transactions = [
            t for t in self.transactions if t['month'] == month
        ]
        self.show_month_summary_graph(month_transactions)

    def details_till_now(self):
        self.show_till_now_summary_graph()

    def export_to_excel(self):
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.append(["Type", "Amount", "Description", "Category", "Month"])

        for transaction in self.transactions:
            if transaction['type'] == 'Income':
                ws.append([
                    "Income", transaction['amount'],
                    transaction['description'], '', transaction['month']
                ])
            elif transaction['type'] == 'Expense':
                ws.append([
                    "Expense", transaction['amount'],
                    transaction['description'],
                    transaction.get('category', ''), transaction['month']
                ])

        filename = 'Budget_transactions.xlsx'
        wb.save(filename)
        messagebox.showinfo("Excel Exported",
                            f"Transaction data exported to {filename}")

    def show_month_summary_graph(self, transactions):
        categories = ['Income', 'Expense']
        amounts = [
            sum([t['amount'] for t in transactions if t['type'] == cat])
            for cat in categories
        ]

        plt.bar(categories, amounts)
        plt.xlabel('Category')
        plt.ylabel('Amount ($)')
        plt.title(f'Summary for {transactions[0]["month"]}')
        plt.show()

    def show_till_now_summary_graph(self):
        total_income = sum(
            [t['amount'] for t in self.transactions if t['type'] == 'Income'])
        total_expense = sum(
            [t['amount'] for t in self.transactions if t['type'] == 'Expense'])
        total_savings = total_income + total_expense

        plt.bar(['Total Income', 'Total Expense', 'Total Savings'],
                [total_income, abs(total_expense), total_savings])
        plt.xlabel('Category')
        plt.ylabel('Amount ($)')
        plt.title('Summary Till Now')
        plt.show()


def main():
    manager = BudgetManager()

    def add_income():
        try:
            amount = float(income_amount_entry.get())
            description = income_desc_entry.get()
            month = month_var.get()
            manager.add_income(amount, description, month)
        except ValueError:
            messagebox.showerror("Invalid input","Please enter a valid amount.")

    def add_expense():
        try:
            amount = float(expense_amount_entry.get())
            category = expense_category_entry.get()
            description = expense_desc_entry.get()
            month = month_var.get()
            manager.add_expense(amount, category, description, month)
        except ValueError:
            messagebox.showerror("Invalid input","Please enter a valid amount.")

    def view_balance():
        month = month_var.get()
        manager.view_balance(month)

    def show_summary():
        month = month_var.get()
        manager.show_summary(month)

    def details_till_now():
        manager.details_till_now()

    # GUI Setup
    root = tk.Tk()
    root.title("Budget Management System")

    month_label = tk.Label(root, text="Select Month:")
    month_label.grid(row=0, column=0, padx=5, pady=5)

    months = ["January", "February", "March", "April", "May", "June", "July","August", "September", "October", "November", "December"]
    month_var = tk.StringVar(root)
    month_var.set("January")  # Set default month
    month_dropdown = tk.OptionMenu(root, month_var, *months)
    month_dropdown.grid(row=0, column=1, padx=0, pady=0)

    income_frame = tk.LabelFrame(root, text="Add Income")
    income_frame.grid(row=1, column=0, padx=10, pady=5, sticky="w")

    income_amount_label = tk.Label(income_frame, text="Amount:")
    income_amount_label.grid(row=0, column=0, padx=5, pady=5)
    income_amount_entry = tk.Entry(income_frame)
    income_amount_entry.grid(row=0, column=1, padx=5, pady=5)

    income_desc_label = tk.Label(income_frame, text="Description:")
    income_desc_label.grid(row=1, column=0, padx=5, pady=5)
    income_desc_entry = tk.Entry(income_frame)
    income_desc_entry.grid(row=1, column=1, padx=5, pady=5)

    add_income_button = tk.Button(income_frame,text="Add Income",command=add_income)
    add_income_button.grid(row=2, column=0, columnspan=2, padx=5, pady=5)

    expense_frame = tk.LabelFrame(root, text="Add Expense")
    expense_frame.grid(row=2, column=0, padx=10, pady=5, sticky="w")

    expense_amount_label = tk.Label(expense_frame, text="Amount:")
    expense_amount_label.grid(row=0, column=0, padx=5, pady=5)
    expense_amount_entry = tk.Entry(expense_frame)
    expense_amount_entry.grid(row=0, column=1, padx=5, pady=5)

    expense_category_label = tk.Label(expense_frame, text="Category:")
    expense_category_label.grid(row=1, column=0, padx=5, pady=5)
    expense_category_entry = tk.Entry(expense_frame)
    expense_category_entry.grid(row=1, column=1, padx=5, pady=5)

    expense_desc_label = tk.Label(expense_frame, text="Description:")
    expense_desc_label.grid(row=2, column=0, padx=5, pady=5)
    expense_desc_entry = tk.Entry(expense_frame)
    expense_desc_entry.grid(row=2, column=1, padx=5, pady=5)

    add_expense_button = tk.Button(expense_frame,text="Add Expense",command=add_expense)
    add_expense_button.grid(row=3, column=0, columnspan=2, padx=5, pady=5)

    action_frame = tk.LabelFrame(root, text="Actions")
    action_frame.grid(row=3, column=0, padx=10, pady=5, sticky="w")

    view_balance_button = tk.Button(action_frame,text="View Balance",command=view_balance)
    view_balance_button.grid(row=0, column=0, padx=5, pady=5)

    show_summary_button = tk.Button(action_frame,text="Show Summary",command=show_summary)
    show_summary_button.grid(row=0, column=1, padx=5, pady=5)

    details_till_now_button = tk.Button(action_frame,text="Details Till Now",command=details_till_now)
    details_till_now_button.grid(row=0, column=2, padx=5, pady=5)

    root.mainloop()
        
if __name__ == "__main__":
    main()
