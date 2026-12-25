
# Python Expense Tracker

## Project Overview

Python Expense Tracker is a command-line application developed as part of my SkillMe Remote Python Internship – Week 2.

The project helps users manage their daily expenses, organise expense records, search transactions, calculate category-wise totals, and export reports in JSON format.

It uses Object-Oriented Programming concepts, separate Python modules, CSV file handling, data cleaning, and exception handling to build a simple and efficient expense management tool.

## Features

- View all recorded expenses.
- Add new expenses.
- Store expenses permanently in a CSV file.
- Clean and validate real-world CSV data.
- Handle blank rows and invalid records without crashing.
- Normalise category names.
- Search expenses using case-insensitive keywords.
- Calculate category-wise expense totals.
- Calculate total expenses.
- Export expense reports in JSON format.
- Retain saved expenses after restarting the application.

## Technologies Used

- Python 3
- Object-Oriented Programming (OOP)
- CSV File Handling
- JSON
- Exception Handling
- VS Code
- Git and GitHub

## Project Structure

```text
expense-summariser/
│
├── main.py
├── expense.py
├── tracker.py
├── README.md
├── .gitignore
│
├── data/
│   └── expenses.csv
│
├── screenshots/
│   ├── main-menu-and-expenses.png
│   ├── add-expense.png
│   ├── case-insensitive-search.png
│   ├── expense-summary-json-export.png
│   └── data-persistence.png
│
└── report.json
```

## File Description

| File | Description |
|---|---|
| `main.py` | Handles the application menu and user interaction. |
| `expense.py` | Contains the Expense class and data validation. |
| `tracker.py` | Contains the ExpenseTracker class and expense operations. |
| `expenses.csv` | Stores expense records. |
| `report.json` | Contains the exported expense summary. |
| `README.md` | Project documentation. |

## How to Run the Project

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project Folder

Open the downloaded project folder in VS Code.

### Step 3: Run the Application

Open the terminal and execute:

```bash
py main.py
```

Alternatively:

```bash
python main.py
```

No additional Python packages are required.

## Application Menu

The application provides the following options:

1. View All Expenses
2. Add New Expense
3. Search Expenses
4. View Expense Summary
5. Export JSON Report
6. Exit

## Screenshots

### 1. Viewing All Expenses

[View Main Menu and Expenses Screenshot](screenshots/main-menu-and-expenses.jpeg)

### 2. Adding a New Expense

[View Add Expense Screenshot](screenshots/add-expense.jpeg)

### 3. Case-Insensitive Expense Search

[View Case-Insensitive Search Screenshot](screenshots/case-insensitive-search.jpeg)

### 4. Expense Summary and JSON Export

[View Expense Summary and JSON Export Screenshot](screenshots/expense-summary-json-export.jpeg)

### 5. Data Persistence

[View Data Persistence Screenshot](screenshots/data-persistence.jpeg)

## Learning Outcomes

Through this project, I gained practical experience in:

- Creating classes and objects in Python.
- Using constructors and class methods.
- Organising code into separate modules.
- Importing and using modules.
- Handling messy and invalid CSV data.
- Implementing exception handling.
- Reading and writing CSV files.
- Exporting structured data into JSON.
- Building menu-driven command-line applications.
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
