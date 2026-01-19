from database.db_handler import insert_expense, get_all_expenses, filter_expenses

def add_expense(amount, category, date, description):
    data = {"amount": float(amount),
            "category": category,
            "date": date,
            "description": description}
    insert_expense(data)

def get_expenses():
    return get_all_expenses()

def get_filtered_expenses(category=None, start_date=None, end_date=None):
    return filter_expenses(category, start_date, end_date)
