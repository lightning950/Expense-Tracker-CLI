# Expense Tracker (CLI Based)

A simple yet structured command-line Expense Tracker built using Python.
This project started as a basic expense logger and was gradually upgraded with additional features like budget tracking, deletion, and data visualization.
It helped me understand how to build a complete mini-application from scratch — including file handling, object-oriented design, error handling, and external library integration.

## Features
- Add expenses with:
  - Name
  - Category
  - Amount
  - Automatic Date (YYYY-MM-DD)

- Persistent storage using CSV file

- View summary:
  - Category-wise totals
  - Overall total spent
  - Budget tracking with percentage usage

- Delete specific expense entries
- Visualize spending distribution using a Pie Chart (Matplotlib)
- Input validation and error handling


## Concepts Used

- Python Functions
- Object-Oriented Programming (OOP)
- File Handling (Read/Write CSV)
- Dictionary-based Aggregation
- Exception Handling
- Data Visualization using Matplotlib
- CLI Menu-based Architecture


## Example Workflow

1. User selects an option from the menu.
2. Expense data is stored as an object.
3. Object is serialized into a CSV file.
4. Data is reconstructed from CSV when needed.
5. Totals are calculated using dictionary aggregation.
6. Matplotlib generates a pie chart visualization.


## Technologies

- Python 3.x
- Matplotlib

##  How to Run
1. Clone the repository: 
git clone https://github.com/lightning950/Expense-Tracker-CLI.git
2. Navigate into the folder
3. Install dependencies:
   pip install -r requirements.txt
   (make sure to install and run it the same python environment)
4. Run the application
   python expense_tracker.py


## Future Improvements / Scope

This project can be extended in multiple ways:
- Filter expenses by month or date range
- Add search functionality
- Add sorting (highest/lowest expense)
- Export reports as PDF
- Convert CLI to GUI (Tkinter)
- Convert to Web App (Flask / Django)
- Add user authentication
- Store data using a database (SQLite / PostgreSQL)

The current version serves as a strong foundational system that can be scaled further.

This project represents my first complete end-to-end CLI application where I handled:

- User interaction
- Data persistence
- Data reconstruction
- Aggregation logic
- Visualization
- Debugging environment issues

It reflects structured problem-solving and iterative improvement rather than just tutorial replication.
