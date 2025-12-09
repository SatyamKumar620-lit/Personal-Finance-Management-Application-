# Personal Finance CLI (Internship Project)

**What is this?**
A small Python CLI app to track income and expenses, set budgets, generate simple reports, and backup/restore data. Built for an internship assignment.

## Quick start

### Linux/macOS/WSL:
1. Clone or unzip the project.
2. Create a virtual environment and install requirements:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
3. Initialize the database:
   ```bash
   python db_init.py
   ```
4. Run the application:
   - **CLI version**: `python main.py`
   - **Web UI (Streamlit)**: `streamlit run app_streamlit.py`

### Windows:
1. Clone or unzip the project.
2. Create a virtual environment and install requirements:
   ```cmd
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. Initialize the database:
   ```cmd
   python db_init.py
   ```
4. Run the application:
   - **CLI version**: `python main.py`
   - **Web UI (Streamlit)**: `streamlit run app_streamlit.py`

## Project structure
- `db_init.py` — creates SQLite database and tables
- `app/` — application modules: auth, transactions, reports, budgets, backup
- `main.py` — CLI entrypoint
- `app_streamlit.py` — Streamlit web UI entrypoint
- `tests/` — pytest tests
- `data/` — database file is `data/personal_finance.db`

## Running tests
Tests use a temporary database. From the project root:
```bash
pytest -q
```

## Features

### 1. User Authentication
- Register with unique username and password
- Secure login with bcrypt password hashing

### 2. Transaction Management
- Add income/expense transactions with categories
- List all transactions with details
- Update existing transactions
- Delete transactions
- Date validation (YYYY-MM-DD format)

### 3. Financial Reports
- Monthly reports showing income, expenses, and savings by category
- Yearly summaries with month-by-month breakdown

### 4. Budget Management
- Set monthly budgets for different categories
- Check budget status (spent vs. budget)
- Automatic warnings when budget is exceeded

### 5. Data Backup & Restore
- Backup database to a file
- Restore from backup file

## Sample Usage

```
# Register a new user
1) Register
Username: john
Password: ****

# Login
2) Login
Username: john
Password: ****

# Add income
a) Add transaction
Type: income
Amount: 5000
Category: Salary
Date: 2025-01-01

# Add expense
a) Add transaction
Type: expense
Amount: 1200
Category: Rent
Date: 2025-01-05

# Set budget
g) Set budget
Year: 2025
Month: 1
Category: Rent
Budget amount: 1500

# View monthly report
e) Monthly report
Year: 2025
Month: 1

# Backup data
i) Backup data
Backup path: backups/backup_2025_01.db
```

## Database Schema

### users
- id (PRIMARY KEY)
- username (UNIQUE)
- password_hash
- created_at

### transactions
- id (PRIMARY KEY)
- user_id (FOREIGN KEY)
- type (income/expense)
- amount
- category
- date
- note
- created_at

### budgets
- id (PRIMARY KEY)
- user_id (FOREIGN KEY)
- year
- month
- category
- amount
- created_at
- UNIQUE(user_id, year, month, category)

## Notes
- The database path can be overridden by setting the environment variable `PF_DB` before running the app or the tests.
- Passwords are hashed using `bcrypt`.
- Budget warnings appear automatically when adding expenses that exceed the budget.
- Budgets can be updated by setting a new budget for the same category/month.

## Submission checklist
- ✓ README included
- ✓ Unit tests included
- ✓ DB schema included
- ✓ Sample commands in README
- ✓ User registration and authentication
- ✓ Income and expense tracking with categories
- ✓ Financial reports (monthly and yearly)
- ✓ Budget management with notifications
- ✓ Data persistence with SQLite
- ✓ Backup and restore functionality
- ✓ Error handling and input validation
