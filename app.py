
from flask import Flask, request, redirect, render_template
from collections import defaultdict
from datetime import datetime

app = Flask(__name__)

expenses = []

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        description = request.form.get("description", "").strip()
        amount = request.form.get("amount", "").strip()
        category = request.form.get("category", "")
        date = request.form.get("date", "")

        if description and amount and category and date:

            try:
                amount = float(amount)
                datetime.strptime(date, "%Y-%m-%d")

                if amount > 0:
                    expenses.append({
                        "description": description,
                        "amount": amount,
                        "category": category,
                        "date": date
                    })

            except ValueError:
                pass

        return redirect("/")

    # Calculate overall expenses
    total = sum(expense["amount"] for expense in expenses)

    # Calculate date-wise summary
    daily_summary = defaultdict(float)

    for expense in expenses:
        daily_summary[expense["date"]] += expense["amount"]

    # Sort summary by date (latest first)
    daily_summary = sorted(
        daily_summary.items(),
        reverse=True
    )

    return render_template(
        "index.html",
        expenses=expenses,
        total=total,
        daily_summary=daily_summary
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
