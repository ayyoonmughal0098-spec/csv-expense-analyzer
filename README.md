# CSV Expense Analyzer

A lightweight Python command-line application that reads expense records from a CSV file, aggregates spending by category, and displays formatted financial summaries in the terminal.

## Features

- **Safe CSV Ingestion:** Uses Python's built-in `csv.DictReader` and `pathlib` to load records cross-platform while converting amounts to `float`.
- **Interactive Menu:** Simple terminal loop allowing users to inspect all transactions, category breakdowns, or the single largest expense.
- **Category Aggregation:** Groups expenses dynamically using dictionaries without external dependencies.
- **Aligned Terminal Tables:** Formats dates, categories, descriptions, and currency values into clean, readable columns using f-strings.

## Project Structure

```text
csv-expense-analyzer/
├── assets/
│   ├── 1.png             # Option 1: Show all expenses
│   ├── 2.png             # Option 2: Totals by category
│   └── 3.png             # Option 3: Biggest expense
├── data/
│   └── expenses.csv      # Sample expense records (date, category, description, amount)
├── main.py               # Core application logic and CLI menu
└── README.md             # Project documentation
```

## Getting Started

### Prerequisites
- Python 3.8 or higher (uses standard library modules only — no external packages required).

### Run the Application
1. Clone or download this repository and navigate into the project folder:
   ```bash
   cd csv-expense-analyzer
   ```
2. Run the script:
   ```bash
   python main.py
   ```

## Terminal Output

### 1.Totals by Category
![Show all expenses](assets/1.png)

### 2.Show All Expenses
![Totals by category](assets/2.png)

### 3. Biggest Expense
![Biggest expense](assets/3.png)
