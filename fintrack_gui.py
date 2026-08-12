print("App starting...")
import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os
from datetime import datetime
import matplotlib.pyplot as plt

# ---------------- FILE SETUP ---------------- #

TRANSACTION_FILE = "transactions.csv"
REPORTS_DIR = "reports"

current_session = 1

if not os.path.exists(TRANSACTION_FILE):
    open(TRANSACTION_FILE, "w").close()

if not os.path.exists(REPORTS_DIR):
    os.makedirs(REPORTS_DIR)

# ---------------- FUNCTIONS ---------------- #

def add_income():

    global current_session

    amount = amount_entry.get().strip()
    category = category_entry.get().strip()

    if amount == "" or category == "":
        messagebox.showerror(
            "Error",
            "Please fill all fields"
        )
        return

    try:
        amount = float(amount)

    except:
        messagebox.showerror(
            "Error",
            "Amount must be numeric"
        )
        return

    session = f"Session {current_session}"

    date = datetime.now().strftime("%Y-%m-%d")

    with open(TRANSACTION_FILE, "a", newline="") as f:

        writer = csv.writer(f)

        writer.writerow([
            session,
            "INCOME",
            amount,
            category,
            date
        ])

    messagebox.showinfo(
        "Success",
        "Income Added Successfully"
    )

    clear_fields()
    load_table()


def add_expense():

    global current_session

    amount = amount_entry.get().strip()
    category = category_entry.get().strip()

    if amount == "" or category == "":
        messagebox.showerror(
            "Error",
            "Please fill all fields"
        )
        return

    try:
        amount = float(amount)

    except:
        messagebox.showerror(
            "Error",
            "Amount must be numeric"
        )
        return

    session = f"Session {current_session}"

    date = datetime.now().strftime("%Y-%m-%d")

    with open(TRANSACTION_FILE, "a", newline="") as f:

        writer = csv.writer(f)

        writer.writerow([
            session,
            "EXPENSE",
            amount,
            category,
            date
        ])

    messagebox.showinfo(
        "Success",
        "Expense Added Successfully"
    )

    clear_fields()
    load_table()


def load_table():

    for row in tree.get_children():
        tree.delete(row)

    with open(TRANSACTION_FILE, "r") as f:

        reader = csv.reader(f)

        for row in reader:

            if row:
                tree.insert("", tk.END, values=row)


def clear_fields():

    amount_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)


def clear_screen():

    for row in tree.get_children():
        tree.delete(row)

    messagebox.showinfo(
        "Screen Cleared",
        "Table cleared from screen.\nData is still stored."
    )


def new_session():

    global current_session

    current_session += 1

    messagebox.showinfo(
        "New Session",
        f"You are now in Session {current_session}"
    )


def delete_selected():

    selected = tree.selection()

    if not selected:

        messagebox.showerror(
            "Error",
            "Select a transaction first"
        )

        return

    item = tree.item(selected)

    values = item["values"]

    remaining_rows = []

    with open(TRANSACTION_FILE, "r") as f:

        reader = csv.reader(f)

        for row in reader:

            if row != [str(v) for v in values]:
                remaining_rows.append(row)

    with open(TRANSACTION_FILE, "w", newline="") as f:

        writer = csv.writer(f)

        writer.writerows(remaining_rows)

    load_table()

    messagebox.showinfo(
        "Deleted",
        "Transaction deleted successfully"
    )


def view_summary():

    selected = tree.selection()

    if not selected:

        messagebox.showerror(
            "Error",
            "Select a row first"
        )

        return

    item = tree.item(selected)

    values = item["values"]

    session = values[0]

    income = 0
    expense = 0

    with open(TRANSACTION_FILE, "r") as f:

        reader = csv.reader(f)

        for row in reader:

            if row[0] == session:

                if row[1] == "INCOME":
                    income += float(row[2])

                elif row[1] == "EXPENSE":
                    expense += float(row[2])

    savings = income - expense

    messagebox.showinfo(
        "Session Summary",
        f"{session}\n\n"
        f"Income: ₹{income}\n\n"
        f"Expense: ₹{expense}\n\n"
        f"Savings: ₹{savings}"
    )


def export_report():

    file_name = f"{REPORTS_DIR}/Report.csv"

    with open(TRANSACTION_FILE, "r") as source:

        reader = csv.reader(source)

        with open(file_name, "w", newline="") as report:

            writer = csv.writer(report)

            writer.writerow([
                "Session",
                "Type",
                "Amount",
                "Category",
                "Date"
            ])

            for row in reader:
                writer.writerow(row)

    messagebox.showinfo(
        "Exported",
        f"Report saved as:\n{file_name}"
    )


def update_dashboard(selected_session=None):

    income = 0
    expense = 0

    with open(TRANSACTION_FILE, "r") as f:

        reader = csv.reader(f)

        for row in reader:

            if row:

                session = row[0]

                if selected_session is None or session == selected_session:

                    if row[1] == "INCOME":
                        income += float(row[2])

                    elif row[1] == "EXPENSE":
                        expense += float(row[2])

    savings = income - expense

    income_value.config(text=f"₹ {income}")
    expense_value.config(text=f"₹ {expense}")
    savings_value.config(text=f"₹ {savings}")


def show_pie_chart():

    selected = tree.selection()

    if not selected:

        messagebox.showerror(
            "Error",
            "Select a session row first"
        )

        return

    item = tree.item(selected)

    values = item["values"]

    session = values[0]

    categories = {}

    with open(TRANSACTION_FILE, "r") as f:

        reader = csv.reader(f)

        for row in reader:

            if row[0] == session:

                if row[1] == "EXPENSE":

                    category = row[3]
                    amount = float(row[2])

                    if category in categories:
                        categories[category] += amount

                    else:
                        categories[category] = amount

    if not categories:

        messagebox.showinfo(
            "No Data",
            "No expense data available"
        )

        return

    labels = list(categories.keys())
    amounts = list(categories.values())

    plt.figure(figsize=(6, 6))

    plt.pie(
        amounts,
        labels=labels,
        autopct="%1.1f%%"
    )

    plt.title(f"{session} Expense Distribution")

    plt.show()


def search_transaction():

    keyword = search_entry.get().strip().lower()

    if keyword == "":
        load_table()
        return

    for row in tree.get_children():
        tree.delete(row)

    with open(TRANSACTION_FILE, "r") as f:

        reader = csv.reader(f)

        for row in reader:

            row_text = " ".join(row).lower()

            if keyword in row_text:

                tree.insert(
                    "",
                    tk.END,
                    values=row
                )

# ---------------- GUI WINDOW ---------------- #

root = tk.Tk()

root.title("FinTrack Budget Tracker")

root.geometry("1450x850")

root.configure(bg="#dbeafe")

# ---------------- SIDEBAR ---------------- #

sidebar = tk.Frame(
    root,
    bg="#1e3a8a",
    width=220
)

sidebar.pack(
    side="left",
    fill="y"
)

logo = tk.Label(
    sidebar,
    text="FinTrack",
    bg="#1e3a8a",
    fg="white",
    font=("Helvetica", 26, "bold")
)

logo.pack(pady=30)

# ---------------- SIDEBAR BUTTON STYLE ---------------- #

sidebar_btn_style = {
    "bg": "#2563eb",
    "fg": "black",
    "activebackground": "#1d4ed8",
    "activeforeground": "white",
    "font": ("Helvetica", 12, "bold"),
    "width": 18,
    "height": 2,
    "bd": 0,
    "relief": "flat",
    "cursor": "hand2",
    "highlightthickness": 0
}

dashboard_btn = tk.Button(
    sidebar,
    text="🏠 Dashboard",
    **sidebar_btn_style
)

dashboard_btn.pack(pady=10)

report_btn = tk.Button(
    sidebar,
    text="📁 Reports",
    command=export_report,
    **sidebar_btn_style
)

report_btn.pack(pady=10)

chart_btn = tk.Button(
    sidebar,
    text="📊 Charts",
    command=show_pie_chart,
    **sidebar_btn_style
)

chart_btn.pack(pady=10)

exit_btn = tk.Button(
    sidebar,
    text="🚪 Exit",
    command=root.destroy,
    bg="#ef4444",
    fg="black",
    activebackground="#dc2626",
    activeforeground="white",
    font=("Helvetica", 12, "bold"),
    width=18,
    height=2,
    bd=0,
    relief="flat",
    cursor="hand2",
    highlightthickness=0
)

exit_btn.pack(pady=10)

# ---------------- MAIN FRAME ---------------- #

main_frame = tk.Frame(
    root,
    bg="#dbeafe"
)

main_frame.pack(
    side="right",
    fill="both",
    expand=True
)

# ---------------- TITLE ---------------- #

title = tk.Label(
    main_frame,
    text="FinTrack Budget Dashboard",
    font=("Helvetica", 30, "bold"),
    bg="#dbeafe",
    fg="#111827"
)

title.pack(pady=20)

# ---------------- DASHBOARD CARDS ---------------- #

card_frame = tk.Frame(
    main_frame,
    bg="#dbeafe"
)

card_frame.pack(pady=20)

income_card = tk.Frame(
    card_frame,
    bg="white",
    width=250,
    height=130,
    bd=2,
    relief="ridge"
)

income_card.grid(row=0, column=0, padx=20)

income_title = tk.Label(
    income_card,
    text="Total Income",
    font=("Helvetica", 16, "bold"),
    bg="white"
)

income_title.pack(pady=10)

income_value = tk.Label(
    income_card,
    text="₹ 0",
    font=("Helvetica", 22, "bold"),
    bg="white",
    fg="green"
)

income_value.pack()

expense_card = tk.Frame(
    card_frame,
    bg="white",
    width=250,
    height=130,
    bd=2,
    relief="ridge"
)

expense_card.grid(row=0, column=1, padx=20)

expense_title = tk.Label(
    expense_card,
    text="Total Expense",
    font=("Helvetica", 16, "bold"),
    bg="white"
)

expense_title.pack(pady=10)

expense_value = tk.Label(
    expense_card,
    text="₹ 0",
    font=("Helvetica", 22, "bold"),
    bg="white",
    fg="red"
)

expense_value.pack()

savings_card = tk.Frame(
    card_frame,
    bg="white",
    width=250,
    height=130,
    bd=2,
    relief="ridge"
)

savings_card.grid(row=0, column=2, padx=20)

savings_title = tk.Label(
    savings_card,
    text="Savings",
    font=("Helvetica", 16, "bold"),
    bg="white"
)

savings_title.pack(pady=10)

savings_value = tk.Label(
    savings_card,
    text="₹ 0",
    font=("Helvetica", 22, "bold"),
    bg="white",
    fg="blue"
)

savings_value.pack()

# ---------------- INPUT FRAME ---------------- #

input_frame = tk.Frame(
    main_frame,
    bg="#dbeafe"
)

input_frame.pack(pady=20)

amount_label = tk.Label(
    input_frame,
    text="Amount:",
    font=("Helvetica", 14, "bold"),
    bg="#dbeafe"
)

amount_label.grid(row=0, column=0, padx=10, pady=10)

amount_entry = tk.Entry(
    input_frame,
    font=("Helvetica", 14),
    width=30
)

amount_entry.grid(row=0, column=1)

category_label = tk.Label(
    input_frame,
    text="Category / Source:",
    font=("Helvetica", 14, "bold"),
    bg="#dbeafe"
)

category_label.grid(row=1, column=0, padx=10, pady=10)

category_entry = tk.Entry(
    input_frame,
    font=("Helvetica", 14),
    width=30
)

category_entry.grid(row=1, column=1)

# ---------------- BUTTON FRAME ---------------- #

btn_frame = tk.Frame(
    main_frame,
    bg="#dbeafe"
)

btn_frame.pack(pady=20)

buttons = [
    ("Add Income", add_income),
    ("Add Expense", add_expense),
    ("View Summary", view_summary),
    ("Export Report", export_report),
    ("Clear Screen", clear_screen),
    ("New Session", new_session),
    ("Delete Selected", delete_selected),
    ("Show Pie Chart", show_pie_chart)
]

# ---------------- BUTTON STYLE ---------------- #

button_style = {
    "bg": "#2563eb",
    "fg": "black",
    "activebackground": "#1d4ed8",
    "activeforeground": "white",
    "font": ("Helvetica", 11, "bold"),
    "width": 18,
    "height": 2,
    "bd": 0,
    "relief": "flat",
    "cursor": "hand2",
    "highlightthickness": 0
}

row_num = 0
col_num = 0

for text, command in buttons:

    btn = tk.Button(
        btn_frame,
        text=text,
        command=command,
        **button_style
    )

    btn.grid(
        row=row_num,
        column=col_num,
        padx=12,
        pady=12
    )

    col_num += 1

    if col_num > 3:
        col_num = 0
        row_num += 1

# ---------------- SEARCH BAR ---------------- #

search_frame = tk.Frame(
    main_frame,
    bg="#dbeafe"
)

search_frame.pack(pady=10)

search_label = tk.Label(
    search_frame,
    text="Search Transaction:",
    font=("Helvetica", 13, "bold"),
    bg="#dbeafe",
    fg="#111827"
)

search_label.grid(row=0, column=0, padx=10)

search_entry = tk.Entry(
    search_frame,
    font=("Helvetica", 13),
    width=30
)

search_entry.grid(row=0, column=1, padx=10)

search_btn = tk.Button(
    search_frame,
    text="Search",
    command=search_transaction,
    bg="#2563eb",
    fg="black",
    activebackground="#1d4ed8",
    activeforeground="white",
    font=("Helvetica", 11, "bold"),
    width=12,
    bd=0,
    relief="flat",
    cursor="hand2",
    highlightthickness=0
)

search_btn.grid(row=0, column=2, padx=10)

reset_btn = tk.Button(
    search_frame,
    text="Reset",
    command=load_table,
    bg="#ef4444",
    fg="black",
    activebackground="#dc2626",
    activeforeground="white",
    font=("Helvetica", 11, "bold"),
    width=12,
    bd=0,
    relief="flat",
    cursor="hand2",
    highlightthickness=0
)

reset_btn.grid(row=0, column=3, padx=10)

# ---------------- TABLE STYLE ---------------- #

style = ttk.Style()

style.theme_use("clam")

style.configure(
    "Treeview",
    background="white",
    foreground="black",
    rowheight=35,
    fieldbackground="white",
    font=("Helvetica", 11)
)

style.configure(
    "Treeview.Heading",
    background="#2563eb",
    foreground="white",
    font=("Helvetica", 12, "bold")
)

# ---------------- TABLE ---------------- #

table_frame = tk.Frame(
    main_frame,
    bg="#dbeafe"
)

table_frame.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=20
)

columns = (
    "Session",
    "Type",
    "Amount",
    "Category",
    "Date"
)

tree = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    height=18
)

for col in columns:

    tree.heading(col, text=col)

    tree.column(
        col,
        width=220,
        anchor="center"
    )

tree.pack(
    fill="both",
    expand=True
)

# ---------------- SESSION CLICK EVENT ---------------- #

def on_row_select(event):

    selected = tree.selection()

    if selected:

        item = tree.item(selected)

        values = item["values"]

        session = values[0]

        update_dashboard(session)

tree.bind(
    "<<TreeviewSelect>>",
    on_row_select
)

# ---------------- LOAD DATA ---------------- #

load_table()

# ---------------- MAIN LOOP ---------------- #

root.mainloop()