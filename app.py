from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

expenses = []


@app.route("/")
def dashboard():
    total_amount = sum(expense["amount"] for expense in expenses)
    total_count = len(expenses)

    category_totals = {}
    highest_expense = None

    for expense in expenses:
        category = expense["category"]
        category_totals[category] = category_totals.get(category, 0) + expense["amount"]

        if highest_expense is None or expense["amount"] > highest_expense["amount"]:
            highest_expense = expense

    average_expense = total_amount / total_count if total_count else 0

    return render_template(
        "index.html",
        expenses=expenses,
        total_amount=total_amount,
        total_count=total_count,
        average_expense=average_expense,
        category_totals=category_totals,
        highest_expense=highest_expense
    )


@app.route("/add", methods=["POST"])
def add_expense():
    title = request.form.get("title")
    category = request.form.get("category")
    amount = float(request.form.get("amount"))
    note = request.form.get("note")

    expenses.append({
        "title": title,
        "category": category,
        "amount": amount,
        "note": note
    })

    return redirect(url_for("dashboard"))


@app.route("/delete/<int:index>")
def delete_expense(index):
    if 0 <= index < len(expenses):
        expenses.pop(index)

    return redirect(url_for("dashboard"))


@app.route("/clear")
def clear_expenses():
    expenses.clear()
    return redirect(url_for("dashboard"))


if __name__ == "__main__":
    app.run(debug=True)