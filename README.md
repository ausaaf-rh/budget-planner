# Budget Planner Project

A simple and intuitive budget management application built with Python that helps you track your income and expenses with visual summaries and Excel export functionality.

## Features

- **Income Tracking**: Add and track income with descriptions and monthly categorization
- **Expense Management**: Record expenses with categories, descriptions, and monthly organization
- **Balance Calculation**: View current balance for specific months or overall
- **Visual Summaries**: Generate bar charts for monthly and overall financial summaries
- **Excel Export**: Automatically export transaction data to Excel files
- **User-Friendly GUI**: Clean tkinter interface for easy interaction

## Requirements

```
tkinter (usually comes with Python)
openpyxl
matplotlib
```

## Installation

1. Clone or download this repository
2. Install the required packages:
   ```bash
   pip install openpyxl matplotlib
   ```
3. Run the application:
   ```bash
   python Budget_Planner_Project.py
   ```

## Usage

### Adding Income
1. Select the month from the dropdown menu
2. Enter the income amount
3. Provide a description (optional)
4. Click "Add Income"

### Adding Expenses
1. Select the month from the dropdown menu
2. Enter the expense amount
3. Specify the category (e.g., "Food", "Transportation", "Entertainment")
4. Provide a description (optional)
5. Click "Add Expense"

### Viewing Balance
- Click "View Balance" to see the current balance for the selected month

### Generating Summaries
- **Show Summary**: Displays a bar chart comparing income vs expenses for the selected month
- **Details Till Now**: Shows overall financial summary including total income, expenses, and savings

## File Structure

```
Budget Planner Project/
├── Budget_Planner_Project.py    # Main application file
└── Budget_transactions.xlsx     # Auto-generated Excel file with transaction data
```

## How It Works

The application uses the [`BudgetManager`](Budget_Planner_Project.py) class to handle all financial operations:

- **Data Storage**: Transactions are stored in memory as a list of dictionaries
- **Excel Integration**: Uses [`openpyxl`](Budget_Planner_Project.py) to export data to Excel format
- **Visualization**: Uses [`matplotlib`](Budget_Planner_Project.py) to create bar charts for financial summaries
- **GUI**: Built with [`tkinter`](Budget_Planner_Project.py) for cross-platform compatibility

## Key Functions

- [`add_income()`](Budget_Planner_Project.py): Records income transactions
- [`add_expense()`](Budget_Planner_Project.py): Records expense transactions
- [`view_balance()`](Budget_Planner_Project.py): Calculates and displays current balance
- [`show_summary()`](Budget_Planner_Project.py): Generates monthly visual summaries
- [`export_to_excel()`](Budget_Planner_Project.py): Exports transaction data to Excel

## Screenshots

The application features:
- Month selection dropdown
- Separate input sections for income and expenses
- Action buttons for balance checking and summary generation
- Automatic Excel file generation after each transaction

## Future Enhancements

- Data persistence between sessions
- Import existing Excel files
- More detailed expense categories
- Budget limit setting and alerts
- Monthly/yearly comparison reports

## License

This project is open source and available under the MIT License.