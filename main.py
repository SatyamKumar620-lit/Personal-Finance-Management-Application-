from db_init import init_db
from app.auth import register, login
from app.transactions import add_transaction, list_transactions, update_transaction, delete_transaction
from app.reports import monthly_report, yearly_summary
from app.budgets import set_budget, check_budget_for_category
from app.backup import backup_db, restore_db
from app.utils import ensure_date_format
import getpass

def main():
    init_db()
    print('Personal Finance CLI')
    while True:
        print('\n1) Register  2) Login  3) Exit')
        choice = input('Choose: ').strip()
        if choice == '1':
            username = input('Username: ').strip()
            password = getpass.getpass('Password: ')
            try:
                register(username, password)
                print('Registered — you can now login.')
            except Exception as e:
                print('Error:', e)
        elif choice == '2':
            username = input('Username: ').strip()
            password = getpass.getpass('Password: ')
            uid = login(username, password)
            if not uid:
                print('Invalid credentials.')
                continue
            user_menu(uid)
        elif choice == '3':
            break
        else:
            print('Invalid choice.')

def user_menu(user_id):
    while True:
        print('\n a) Add transaction  b) List transactions  c) Update transaction  d) Delete transaction')
        print(' e) Monthly report  f) Yearly report  g) Set budget  h) Check budget')
        print(' i) Backup data  j) Restore data  q) Logout')
        ch = input('Enter: ').strip().lower()
        if ch == 'a':
            ttype = input('Type (income/expense): ').strip().lower()
            try:
                amount = float(input('Amount: ').strip())
                if amount <= 0:
                    print('Amount must be positive.')
                    continue
            except ValueError:
                print('Invalid amount.')
                continue
            category = input('Category: ').strip()
            date = input('Date (YYYY-MM-DD): ').strip()
            if not ensure_date_format(date):
                print('Invalid date format. Use YYYY-MM-DD.')
                continue
            note = input('Note (optional): ').strip() or None
            try:
                add_transaction(user_id, ttype, amount, category, date, note)
                print('Transaction added.')
                res = check_budget_for_category(user_id, int(date[:4]), int(date[5:7]), category)
                if res and ttype == 'expense' and res['over'] > 0:
                    print(f"⚠️  WARNING: Budget exceeded for {category}! Over by {res['over']:.2f}")
            except Exception as e:
                print('Error:', e)
        elif ch == 'b':
            rows = list_transactions(user_id)
            if not rows:
                print('No transactions.')
            else:
                print('\nID | Type | Amount | Category | Date | Note')
                for r in rows:
                    print(f"{r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5] or ''}")
        elif ch == 'c':
            try:
                tx_id = int(input('Transaction ID: ').strip())
                print('Leave blank to keep current value.')
                ttype = input('Type (income/expense): ').strip().lower() or None
                amt_str = input('Amount: ').strip()
                amount = float(amt_str) if amt_str else None
                category = input('Category: ').strip() or None
                date = input('Date (YYYY-MM-DD): ').strip() or None
                note = input('Note: ').strip() or None
                fields = {}
                if ttype: fields['type'] = ttype
                if amount: fields['amount'] = amount
                if category: fields['category'] = category
                if date: fields['date'] = date
                if note: fields['note'] = note
                if update_transaction(tx_id, **fields):
                    print('Transaction updated.')
                else:
                    print('No changes made.')
            except Exception as e:
                print('Error:', e)
        elif ch == 'd':
            try:
                tx_id = int(input('Transaction ID to delete: ').strip())
                confirm = input(f'Delete transaction {tx_id}? (yes/no): ').strip().lower()
                if confirm == 'yes':
                    delete_transaction(tx_id)
                    print('Transaction deleted.')
            except Exception as e:
                print('Error:', e)
        elif ch == 'e':
            try:
                y = int(input('Year (YYYY): '))
                m = int(input('Month (1-12): '))
                rpt = monthly_report(user_id, y, m)
                print(f'\n--- Monthly Report {y}-{m:02d} ---')
                print('Totals:', rpt.get('totals', {}))
                income = rpt.get('totals', {}).get('income', 0)
                expense = rpt.get('totals', {}).get('expense', 0)
                print(f'Savings: {income - expense:.2f}')
                print('By Category:', rpt.get('by_category', {}))
            except Exception as e:
                print('Error:', e)
        elif ch == 'f':
            try:
                y = int(input('Year (YYYY): '))
                summary = yearly_summary(user_id, y)
                print(f'\n--- Yearly Summary {y} ---')
                for month, data in sorted(summary.items()):
                    income = data.get('income', 0)
                    expense = data.get('expense', 0)
                    print(f'Month {month:02d}: Income={income:.2f}, Expense={expense:.2f}, Savings={income-expense:.2f}')
            except Exception as e:
                print('Error:', e)
        elif ch == 'g':
            try:
                y = int(input('Year: '))
                m = int(input('Month: '))
                cat = input('Category: ').strip()
                amt = float(input('Budget amount: '))
                set_budget(user_id, y, m, cat, amt)
                print('Budget set.')
            except Exception as e:
                print('Error:', e)
        elif ch == 'h':
            try:
                y = int(input('Year: '))
                m = int(input('Month: '))
                cat = input('Category: ').strip()
                res = check_budget_for_category(user_id, y, m, cat)
                if res:
                    print(f"\nBudget: {res['budget']:.2f}")
                    print(f"Spent: {res['total_spent']:.2f}")
                    print(f"Remaining: {res['budget'] - res['total_spent']:.2f}")
                    if res['over'] > 0:
                        print(f"⚠️  OVER BUDGET by {res['over']:.2f}")
                else:
                    print('No budget set for this category/month.')
            except Exception as e:
                print('Error:', e)
        elif ch == 'i':
            try:
                path = input('Backup path (press Enter for default): ').strip() or None
                result = backup_db(path)
                print(f'Backup created: {result}')
            except Exception as e:
                print('Error:', e)
        elif ch == 'j':
            try:
                path = input('Backup file path: ').strip()
                confirm = input('This will overwrite current data. Continue? (yes/no): ').strip().lower()
                if confirm == 'yes':
                    restore_db(path)
                    print('Data restored.')
            except Exception as e:
                print('Error:', e)
        elif ch == 'q':
            break
        else:
            print('Unknown option.')

if __name__ == '__main__':
    main()
