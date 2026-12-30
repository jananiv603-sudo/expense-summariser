
# Python Expense Tracker

## Project Overview

Python Expense Tracker is a command-line application developed as part of my SkillMe Remote Python Internship.

The project helps users manage their daily expenses, organise expense records, search transactions, calculate category-wise totals, and export reports.

It was developed progressively across three weeks:

Week 1: Reading CSV files and generating expense summaries.

Week 2: Implementing Object-Oriented Programming, data cleaning, validation, and JSON report export.

Week 3: Integrating SQLite database storage, SQL queries, command-line arguments, and error handling.

The application uses Python, SQLite, CSV file handling, JSON, and Object-Oriented Programming concepts. 

## Features

Week 1 – CSV Expense Summary

- Read expense records from CSV files.
- Calculate category-wise expense totals.
- Calculate total expenses.
- Display expense summaries in the terminal.

Week 2 – Classes, Modules and Clean Data

- View all recorded expenses.
- Add new expenses.
- Store expenses permanently in a CSV file.
- Clean and validate real-world CSV data.
- Handle blank rows and invalid records.
- Normalise category names.
- Search expenses using case-insensitive keywords.
- Export expense reports in JSON format.
- Retain saved expenses after restarting the application.

Week 3 – SQLite Database and Error Handling

- Integrated SQLite database using Python's built-in sqlite3 module.
- Created and managed an expenses database.
- Implemented database operations using SQL queries.
- Added expenses to the SQLite database.
- Retrieved all expense records.
- Calculated category-wise totals using SQL GROUP BY.
- Imported cleaned expense records from CSV into SQLite.
- Prevented duplicate records during repeated imports.
- Implemented command-line commands using argparse.
- Added month-wise expense filtering.
- Implemented friendly error handling for missing files and invalid amounts.
- Exported database records into CSV format.
- Added expense deletion functionality.

## Technologies Used

- Python 3
- Object-Oriented Programming (OOP)
- CSV File Handling
- JSON
- Exception Handling
- VS Code
- Git and GitHub
- SQLite
- SQL Queries
- sqlite3
- argparse

## Project Structure

expense-summariser/
│
├── __pycache__/
│   ├── db.cpython-312.pyc
│   ├── expense.cpython-312.pyc
│   └── tracker.cpython-312.pyc
│
├── data/
│   └── expenses.csv
│
├── screenshots/
│   ├── add-expense.jpeg
│   ├── case-insensitive-search.jpeg
│   ├── data-persistence.jpeg
│   ├── expense-summary-json-export.jpeg
│   └── main-menu-and-expenses.jpeg
│
├── screenshots3/
│   ├── database-import.jpeg
│   ├── expense-summary.jpeg
│   ├── filter-error-handling.jpeg
│   └── sqlite-export-code.jpeg
│
├── .gitignore
├── db.py
├── expense.py
├── expenses.db
├── export.csv
├── main.py
├── README.md
├── report.json
└── tracker.py

## File Description

| File | Description |
|---|---|
| `main.py` | Handles command-line arguments and application operations. |
| `expense.py` | Contains the Expense class and data validation. |
| `tracker.py` | Contains the ExpenseTracker class and expense operations. |
| `db.py` | Handles SQLite database connection and SQL operations. |
| `expenses.csv` | Contains the original expense records. |
| `report.json` | Contains the exported JSON expense summary. |
| `expenses.db` | SQLite database storing expense records. |
| `export.csv` | CSV file generated from the database. |
| `README.md` | Project documentation. |

## How to Run the Project

### Step 1: Clone the Repository
```bash
git clone https://github.com/jananiv603-sudo/expense-summariser.git
```
### Step 2: Open the Project Folder
Open the downloaded project folder in VS Code.

### Step 3: Run the Application
Use the terminal to execute the required commands.
```bash
py main.py --help
```
No additional Python packages are required.

## Week 3 – Command-Line Usage

### 1. Display Available Commands
```bash
py main.py --help
```
### 2. Import Expenses from CSV
```bash
py main.py import data/expenses.csv
```
### 3. View All Expenses
```bash
py main.py list
```
### 4. Add a New Expense
```bash
py main.py add --date 2025-04-01 --category Food --description "Lunch" --amount 150
```
### 5. View Category-Wise Summary
```bash
py main.py summary
```
### 6. Filter Expenses by Month
```bash
py main.py summary --month 2025-03
```
### 7. Search Expenses
```bash
py main.py search Food
```
### 8. Delete an Expense
```bash
py main.py delete ID
```
Replace `ID` with the actual expense ID.

### 9. Export Expenses to CSV
```bash
py main.py export --format csv
```
## Screenshots

### 1. Viewing All Expenses
[View Main Menu and Expenses](screenshots/main-menu-and-expenses.jpeg)

### 2. Adding a New Expense
[View Add Expense](screenshots/add-expense.jpeg)

### 3. Case-Insensitive Expense Search
[View Search Screenshot](screenshots/case-insensitive-search.jpeg)

### 4. Expense Summary and JSON Export
[View Expense Summary](screenshots/expense-summary-json-export.jpeg)

### 5. Data Persistence
[View Data Persistence](screenshots/data-persistence.jpeg)

### Week 3 – SQLite Database and Error Handling

### 1. Database Import and Duplicate Detection
[View Database Import and Duplicate Detection](screenshots3/database-import.jpeg)

### 2. Expense List and Category Summary
[View Expense List and Category Summary](screenshots3/expense-summary.jpeg)

### 3. Month Filtering and Error Handling
[View Month Filtering and Error Handling](screenshots3/filter-error-handling.jpeg)

### 4. SQLite Export and Code
[View SQLite Export and Code](screenshots3/sqlite-export-code.jpeg)

## Learning Outcomes

Through this project, I gained practical experience in:

- Creating classes and objects in Python.
- Organising code into separate modules.
- Handling messy and invalid CSV data.
- Reading and writing CSV and JSON files.
- Working with SQLite databases.
- Writing SQL queries using parameterised placeholders.
- Using SQL GROUP BY for category-wise summaries.
- Implementing command-line interfaces using argparse.
- Filtering records using SQL queries.
- Handling errors and duplicate records.
- Exporting database records into CSV.
- Working with Git and GitHub.

## Author

**Janani**

Python Developer | Aspiring Software Developer

Developed as part of the SkillMe Remote Python Internship.

## Acknowledgement

I would like to thank **SkillMe** for providing this internship opportunity and helping me improve my practical Python programming skills.

This project has helped me strengthen my understanding of Python programming, Object-Oriented Programming, file handling, and real-world data processing.

## Thank You!

Thank you for visiting my Python Expense Tracker project!

Feel free to explore the repository and its features.
