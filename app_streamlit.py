import streamlit as st
import pandas as pd
from datetime import datetime, date
from db_init import init_db
from app.auth import register, login
from app.transactions import add_transaction, list_transactions, update_transaction, delete_transaction
from app.reports import monthly_report, yearly_summary
from app.budgets import set_budget, check_budget_for_category
from app.backup import backup_db, restore_db

# Initialize database
init_db()

# Page config
st.set_page_config(page_title="Personal Finance Manager", page_icon="💰", layout="wide")

# Session state
if 'user_id' not in st.session_state:
    st.session_state.user_id = None
if 'username' not in st.session_state:
    st.session_state.username = None

def logout():
    st.session_state.user_id = None
    st.session_state.username = None
    st.rerun()

# Auth page
if st.session_state.user_id is None:
    st.title("💰 Personal Finance Manager")
    tab1, tab2 = st.tabs(["Login", "Register"])
    
    with tab1:
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            if st.form_submit_button("Login"):
                uid = login(username, password)
                if uid:
                    st.session_state.user_id = uid
                    st.session_state.username = username
                    st.success("Login successful!")
                    st.rerun()
                else:
                    st.error("Invalid credentials")
    
    with tab2:
        with st.form("register_form"):
            new_username = st.text_input("Username")
            new_password = st.text_input("Password", type="password")
            if st.form_submit_button("Register"):
                try:
                    register(new_username, new_password)
                    st.success("Registration successful! Please login.")
                except Exception as e:
                    st.error(f"Error: {e}")
else:
    # Main app
    st.title(f"💰 Personal Finance Manager")
    st.sidebar.title(f"Welcome, {st.session_state.username}!")
    if st.sidebar.button("Logout"):
        logout()
    
    menu = st.sidebar.radio("Menu", [
        "📊 Dashboard",
        "➕ Add Transaction",
        "📋 Transactions",
        "📈 Reports",
        "🎯 Budgets",
        "💾 Backup & Restore"
    ])
    
    # Dashboard
    if menu == "📊 Dashboard":
        st.header("Dashboard")
        col1, col2, col3 = st.columns(3)
        
        # Get current month data
        now = datetime.now()
        report = monthly_report(st.session_state.user_id, now.year, now.month)
        income = report.get('totals', {}).get('income', 0)
        expense = report.get('totals', {}).get('expense', 0)
        savings = income - expense
        
        col1.metric("Income", f"${income:,.2f}")
        col2.metric("Expenses", f"${expense:,.2f}")
        col3.metric("Savings", f"${savings:,.2f}", delta=f"{savings:,.2f}")
        
        # Recent transactions
        st.subheader("Recent Transactions")
        rows = list_transactions(st.session_state.user_id)
        if rows:
            df = pd.DataFrame(rows[:10], columns=['ID', 'Type', 'Amount', 'Category', 'Date', 'Note'])
            st.dataframe(df, use_container_width=True, hide_index=True)
        else:
            st.info("No transactions yet")
    
    # Add Transaction
    elif menu == "➕ Add Transaction":
        st.header("Add Transaction")
        with st.form("add_transaction"):
            col1, col2 = st.columns(2)
            ttype = col1.selectbox("Type", ["income", "expense"])
            amount = col2.number_input("Amount", min_value=0.01, step=0.01)
            category = st.text_input("Category", placeholder="e.g., Salary, Rent, Food")
            trans_date = st.date_input("Date", value=date.today())
            note = st.text_area("Note (optional)")
            
            if st.form_submit_button("Add Transaction"):
                try:
                    add_transaction(st.session_state.user_id, ttype, amount, category, 
                                  trans_date.strftime('%Y-%m-%d'), note or None)
                    st.success("Transaction added!")
                    
                    # Check budget
                    res = check_budget_for_category(st.session_state.user_id, 
                                                   trans_date.year, trans_date.month, category)
                    if res and ttype == 'expense' and res['over'] > 0:
                        st.warning(f"⚠️ Budget exceeded for {category}! Over by ${res['over']:.2f}")
                except Exception as e:
                    st.error(f"Error: {e}")
    
    # Transactions
    elif menu == "📋 Transactions":
        st.header("All Transactions")
        rows = list_transactions(st.session_state.user_id)
        
        if rows:
            df = pd.DataFrame(rows, columns=['ID', 'Type', 'Amount', 'Category', 'Date', 'Note'])
            st.dataframe(df, use_container_width=True, hide_index=True)
            
            # Delete transaction
            st.subheader("Delete Transaction")
            tx_id = st.number_input("Transaction ID to delete", min_value=1, step=1)
            if st.button("Delete"):
                try:
                    delete_transaction(tx_id)
                    st.success("Transaction deleted!")
                    st.rerun()
                except Exception as e:
                    st.error(f"Error: {e}")
        else:
            st.info("No transactions found")
    
    # Reports
    elif menu == "📈 Reports":
        st.header("Financial Reports")
        report_type = st.radio("Report Type", ["Monthly", "Yearly"])
        
        if report_type == "Monthly":
            col1, col2 = st.columns(2)
            year = col1.number_input("Year", min_value=2000, max_value=2100, value=datetime.now().year)
            month = col2.number_input("Month", min_value=1, max_value=12, value=datetime.now().month)
            
            if st.button("Generate Report"):
                report = monthly_report(st.session_state.user_id, year, month)
                
                st.subheader(f"Report for {year}-{month:02d}")
                col1, col2, col3 = st.columns(3)
                income = report.get('totals', {}).get('income', 0)
                expense = report.get('totals', {}).get('expense', 0)
                col1.metric("Income", f"${income:,.2f}")
                col2.metric("Expenses", f"${expense:,.2f}")
                col3.metric("Savings", f"${income - expense:,.2f}")
                
                # By category
                if report.get('by_category'):
                    st.subheader("By Category")
                    cat_data = []
                    for cat, vals in report['by_category'].items():
                        cat_data.append({
                            'Category': cat,
                            'Income': vals.get('income', 0),
                            'Expense': vals.get('expense', 0)
                        })
                    df = pd.DataFrame(cat_data)
                    st.dataframe(df, use_container_width=True, hide_index=True)
        
        else:  # Yearly
            year = st.number_input("Year", min_value=2000, max_value=2100, value=datetime.now().year)
            
            if st.button("Generate Report"):
                summary = yearly_summary(st.session_state.user_id, year)
                
                if summary:
                    st.subheader(f"Yearly Summary {year}")
                    data = []
                    for month, vals in sorted(summary.items()):
                        income = vals.get('income', 0)
                        expense = vals.get('expense', 0)
                        data.append({
                            'Month': f"{month:02d}",
                            'Income': income,
                            'Expense': expense,
                            'Savings': income - expense
                        })
                    df = pd.DataFrame(data)
                    st.dataframe(df, use_container_width=True, hide_index=True)
                    st.line_chart(df.set_index('Month')[['Income', 'Expense', 'Savings']])
                else:
                    st.info("No data for this year")
    
    # Budgets
    elif menu == "🎯 Budgets":
        st.header("Budget Management")
        
        tab1, tab2 = st.tabs(["Set Budget", "Check Budget"])
        
        with tab1:
            with st.form("set_budget"):
                col1, col2 = st.columns(2)
                year = col1.number_input("Year", min_value=2000, max_value=2100, value=datetime.now().year)
                month = col2.number_input("Month", min_value=1, max_value=12, value=datetime.now().month)
                category = st.text_input("Category")
                amount = st.number_input("Budget Amount", min_value=0.01, step=0.01)
                
                if st.form_submit_button("Set Budget"):
                    try:
                        set_budget(st.session_state.user_id, year, month, category, amount)
                        st.success("Budget set!")
                    except Exception as e:
                        st.error(f"Error: {e}")
        
        with tab2:
            col1, col2 = st.columns(2)
            year = col1.number_input("Year", min_value=2000, max_value=2100, value=datetime.now().year, key="check_year")
            month = col2.number_input("Month", min_value=1, max_value=12, value=datetime.now().month, key="check_month")
            category = st.text_input("Category", key="check_cat")
            
            if st.button("Check Budget"):
                res = check_budget_for_category(st.session_state.user_id, year, month, category)
                if res:
                    col1, col2, col3 = st.columns(3)
                    col1.metric("Budget", f"${res['budget']:,.2f}")
                    col2.metric("Spent", f"${res['total_spent']:,.2f}")
                    remaining = res['budget'] - res['total_spent']
                    col3.metric("Remaining", f"${remaining:,.2f}")
                    
                    if res['over'] > 0:
                        st.error(f"⚠️ OVER BUDGET by ${res['over']:.2f}")
                    else:
                        st.success("✅ Within budget")
                else:
                    st.info("No budget set for this category/month")
    
    # Backup & Restore
    elif menu == "💾 Backup & Restore":
        st.header("Backup & Restore")
        
        tab1, tab2 = st.tabs(["Backup", "Restore"])
        
        with tab1:
            backup_path = st.text_input("Backup path (optional)", placeholder="Leave empty for default")
            if st.button("Create Backup"):
                try:
                    result = backup_db(backup_path or None)
                    st.success(f"Backup created: {result}")
                except Exception as e:
                    st.error(f"Error: {e}")
        
        with tab2:
            restore_path = st.text_input("Backup file path")
            st.warning("⚠️ This will overwrite current data!")
            if st.button("Restore from Backup"):
                if restore_path:
                    try:
                        restore_db(restore_path)
                        st.success("Data restored!")
                        st.rerun()
                    except Exception as e:
                        st.error(f"Error: {e}")
                else:
                    st.error("Please provide backup file path")
