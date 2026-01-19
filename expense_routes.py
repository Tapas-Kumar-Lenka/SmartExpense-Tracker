from flask import Blueprint, render_template, request, jsonify
from services.expense_service import add_expense, get_expenses, get_filtered_expenses
import plotly.graph_objs as go
import plotly.offline as pyo

expense_bp = Blueprint("expense_bp", __name__)

@expense_bp.route("/")
def index():
    expenses = get_expenses()
    # Prepare pie chart
    categories = [e['category'] for e in expenses]
    amounts = [e['amount'] for e in expenses]
    fig = go.Figure([go.Pie(labels=categories, values=amounts)])
    chart = pyo.plot(fig, output_type="div")
    return render_template("index.html", expenses=expenses, chart=chart)

@expense_bp.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        add_expense(
            amount=request.form["amount"],
            category=request.form["category"],
            date=request.form["date"],
            description=request.form["description"]
        )
    return render_template("add_expense.html")

@expense_bp.route("/filter", methods=["POST"])
def filter_data():
    # Get multiple categories as a list
    categories = request.form.getlist("category[]") or request.form.getlist("category")
    start_date = request.form.get("start_date")
    end_date = request.form.get("end_date")

    filtered = []

    # If multiple categories are selected, query them individually and combine
    if categories:
        for cat in categories:
            filtered.extend(get_filtered_expenses(category=cat, start_date=start_date, end_date=end_date))
        # Remove duplicates (if any)
        filtered = [dict(t) for t in {tuple(d.items()) for d in filtered}]
    else:
        filtered = get_filtered_expenses(start_date=start_date, end_date=end_date)

    # Return only necessary fields as JSON
    filtered_json = [{
        "date": e["date"],
        "category": e["category"],
        "amount": e["amount"],
        "description": e["description"]
    } for e in filtered]

    return jsonify(filtered_json)
