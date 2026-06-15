import csv

def add_expense(amount, category):
    with open("expenses.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([amount, category])

def show_total():
    total = 0

    with open("expenses.csv", "r") as f:
        reader = csv.reader(f)

        for row in reader:
            total += float(row[0])

    print("Total Expense:", total)


add_expense(500, "Food")
add_expense(1000, "Travel")
add_expense(250, "Snacks")
add_expense(800, "Shopping")

show_total()
