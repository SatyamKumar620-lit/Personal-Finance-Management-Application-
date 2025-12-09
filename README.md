# Streamlit Web UI Guide

## 🚀 Quick Start

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Initialize database:**
   ```bash
   python db_init.py
   ```

3. **Run the Streamlit app:**
   ```bash
   streamlit run app_streamlit.py
   ```

4. **Open your browser:**
   - The app will automatically open at `http://localhost:8501`
   - If not, navigate to the URL shown in the terminal

## 📱 Features

### 🔐 Authentication
- **Register**: Create a new account with username and password
- **Login**: Access your personal finance dashboard

### 📊 Dashboard
- View current month's income, expenses, and savings
- See recent transactions at a glance
- Quick overview of your financial status

### ➕ Add Transaction
- Add income or expense entries
- Categorize transactions (Salary, Rent, Food, etc.)
- Add optional notes
- Automatic budget warnings when exceeded

### 📋 Transactions
- View all your transactions in a table
- Delete transactions by ID
- Easy-to-read format with all details

### 📈 Reports
- **Monthly Reports**: 
  - Total income, expenses, and savings
  - Breakdown by category
- **Yearly Reports**:
  - Month-by-month summary
  - Visual chart showing trends
  - Compare income vs expenses over time

### 🎯 Budgets
- **Set Budget**: Create monthly budgets for categories
- **Check Budget**: 
  - See how much you've spent
  - View remaining budget
  - Get warnings when over budget

### 💾 Backup & Restore
- **Backup**: Save your database to a file
- **Restore**: Restore from a previous backup
- Protect your financial data

## 💡 Tips

- Use consistent category names (e.g., "Food" not "food" or "FOOD")
- Set budgets at the start of each month
- Review monthly reports to track spending habits
- Create regular backups of your data
- The dashboard shows current month data automatically

## 🎨 UI Features

- Clean, modern interface
- Responsive design
- Real-time updates
- Color-coded metrics
- Interactive charts for yearly reports
- Easy navigation with sidebar menu

## 🔧 Troubleshooting

**App won't start:**
- Make sure all dependencies are installed: `pip install -r requirements.txt`
- Check if database is initialized: `python db_init.py`

**Can't login:**
- Verify you've registered an account first
- Check username and password are correct

**Data not showing:**
- Make sure you're logged in
- Add some transactions first
- Check the correct year/month in reports

