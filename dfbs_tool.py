import os
import shutil
import sqlite3
import json
import csv
from datetime import datetime, timedelta
from tkinter import *
from tkinter import ttk, filedialog, messagebox
import matplotlib.pyplot as plt

# ----------------------------------
# DARK MODE SETTINGS
# ----------------------------------
BG = "#1e1e1e"
FG = "#ffffff"
BTN = "#3c3c3c"
TABLE_BG = "#2b2b2b"

# ----------------------------------
# BROWSER HISTORY PATHS (WINDOWS)
# ----------------------------------
BROWSER_PATHS = {
    "Chrome": os.path.join(os.getenv("LOCALAPPDATA", ""), r"Google\Chrome\User Data\Default\History"),
    "Edge": os.path.join(os.getenv("LOCALAPPDATA", ""), r"Microsoft\Edge\User Data\Default\History"),
    "Brave": os.path.join(os.getenv("LOCALAPPDATA", ""), r"BraveSoftware\Brave-Browser\User Data\Default\History"),
    "Firefox": os.path.join(os.getenv("APPDATA", ""), r"Mozilla\Firefox\Profiles"),
}

data_rows = []
filtered_rows = []


# ----------------------------------
# CHROME / EDGE / BRAVE TIMESTAMP CONVERTER
# ----------------------------------
def chrome_time_to_readable(microsec):
    if not microsec:
        return ""
    base_date = datetime(1601, 1, 1)
    return (base_date + timedelta(microseconds=microsec)).strftime("%Y-%m-%d %H:%M:%S.%f")


# ----------------------------------
# FIREFOX HISTORY FILE LOCATOR
# ----------------------------------
def find_firefox_history():
    base = BROWSER_PATHS["Firefox"]
    if not os.path.exists(base):
        return None
    for profile in os.listdir(base):
        candidate = os.path.join(base, profile, "places.sqlite")
        if os.path.exists(candidate):
            return candidate
    return None


# ----------------------------------
# EXTRACT HISTORY
# ----------------------------------
def extract_history(browser):
    global data_rows, filtered_rows
    data_rows = []

    if browser == "Firefox":
        db_path = find_firefox_history()
        query = """
            SELECT url, title, visit_count, last_visit_date
            FROM moz_places
            WHERE last_visit_date IS NOT NULL
            ORDER BY last_visit_date DESC
        """
    else:
        db_path = BROWSER_PATHS.get(browser)
        query = """
            SELECT url, title, visit_count, last_visit_time
            FROM urls
            ORDER BY last_visit_time DESC
        """

    if not db_path or not os.path.exists(db_path):
        messagebox.showerror("Error", f"History database not found for {browser}.")
        return

    temp_db = f"temp_{browser.lower()}_history.sqlite"
    try:
        shutil.copy2(db_path, temp_db)
        conn = sqlite3.connect(temp_db)
        cursor = conn.cursor()
        cursor.execute(query)
        rows = cursor.fetchall()
        conn.close()

        for url, title, visits, last_visit in rows:
            if browser == "Firefox":
                ts = (
                    datetime.fromtimestamp(last_visit / 1_000_000).strftime("%Y-%m-%d %H:%M:%S.%f")
                    if last_visit
                    else ""
                )
            else:
                ts = chrome_time_to_readable(last_visit)
            data_rows.append((url or "", title or "", visits or 0, ts))

        filtered_rows = list(data_rows)
        refresh_table(filtered_rows)
        messagebox.showinfo("Success", f"Extracted {len(data_rows)} entries from {browser}.")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to extract history: {e}")
    finally:
        if os.path.exists(temp_db):
            try:
                os.remove(temp_db)
            except OSError:
                pass


# ----------------------------------
# TABLE REFRESH & FILTER
# ----------------------------------
def refresh_table(rows):
    for item in tree.get_children():
        tree.delete(item)
    for row in rows:
        tree.insert("", END, values=row)


def filter_table(*args):
    global filtered_rows
    keyword = search_var.get().strip().lower()
    if not keyword:
        filtered_rows = list(data_rows)
    else:
        filtered_rows = [
            row for row in data_rows
            if keyword in row[0].lower() or keyword in row[1].lower()
        ]
    refresh_table(filtered_rows)


# ----------------------------------
# EXPORTS
# ----------------------------------
def export_csv():
    if not filtered_rows:
        messagebox.showwarning("Warning", "No data available to export.")
        return
    file_path = filedialog.asksaveasfilename(
        defaultextension=".csv", filetypes=[("CSV Files", "*.csv")]
    )
    if not file_path:
        return
    try:
        with open(file_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["URL", "Title", "Visits", "Last Visit"])
            writer.writerows(filtered_rows)
        messagebox.showinfo("Success", "CSV exported.")
    except Exception as e:
        messagebox.showerror("Error", f"CSV export failed: {e}")


def export_json():
    if not filtered_rows:
        messagebox.showwarning("Warning", "No data available to export.")
        return
    file_path = filedialog.asksaveasfilename(
        defaultextension=".json", filetypes=[("JSON Files", "*.json")]
    )
    if not file_path:
        return
    try:
        payload = [
            {"url": r[0], "title": r[1], "visits": r[2], "last_visit": r[3]}
            for r in filtered_rows
        ]
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=4, ensure_ascii=False)
        messagebox.showinfo("Success", "JSON exported.")
    except Exception as e:
        messagebox.showerror("Error", f"JSON export failed: {e}")


# ----------------------------------
# TIMELINE GRAPH
# ----------------------------------
def show_timeline():
    if not filtered_rows:
        messagebox.showwarning("Warning", "No data available to plot.")
        return
    timestamps = []
    for row in filtered_rows:
        if row[3]:
            try:
                timestamps.append(datetime.strptime(row[3], "%Y-%m-%d %H:%M:%S.%f"))
            except ValueError:
                continue
    if not timestamps:
        messagebox.showwarning("Warning", "No valid timestamps found.")
        return
    timestamps.sort()
    plt.figure(figsize=(10, 5))
    plt.plot(range(len(timestamps)), timestamps)
    plt.title("Browsing Activity Timeline")
    plt.xlabel("Entries")
    plt.ylabel("Time")
    plt.tight_layout()
    plt.show()


# ----------------------------------
# GUI SETUP
# ----------------------------------
root = Tk()
root.title("Digital Forensics Browser History Tool")
root.geometry("1100x650")
root.configure(bg=BG)

Label(
    root,
    text="Browser History Forensics Tool",
    font=("Segoe UI", 18, "bold"),
    bg=BG,
    fg=FG,
).pack(pady=10)

browser_var = StringVar(value="Chrome")
browser_dropdown = ttk.Combobox(
    root,
    textvariable=browser_var,
    values=["Chrome", "Edge", "Brave", "Firefox"],
    state="readonly",
    width=20,
)
browser_dropdown.pack(pady=5)

btn_frame = Frame(root, bg=BG)
btn_frame.pack(pady=10)

Button(
    btn_frame, text="Extract History", bg=BTN, fg=FG,
    command=lambda: extract_history(browser_var.get()), width=15
).grid(row=0, column=0, padx=5)
Button(
    btn_frame, text="Export CSV", bg=BTN, fg=FG,
    command=export_csv, width=15
).grid(row=0, column=1, padx=5)
Button(
    btn_frame, text="Export JSON", bg=BTN, fg=FG,
    command=export_json, width=15
).grid(row=0, column=2, padx=5)
Button(
    btn_frame, text="Timeline Graph", bg=BTN, fg=FG,
    command=show_timeline, width=15
).grid(row=0, column=3, padx=5)

search_var = StringVar()
search_var.trace_add("write", filter_table)
search_entry = Entry(
    root, textvariable=search_var, bg=TABLE_BG, fg=FG,
    insertbackground=FG, width=50
)
search_entry.pack(pady=8)

table_frame = Frame(root, bg=BG)
table_frame.pack(fill=BOTH, expand=True, padx=15, pady=10)

columns = ("URL", "Title", "Visits", "Last Visit")
tree = ttk.Treeview(table_frame, columns=columns, show="headings")
for col in columns:
    tree.heading(col, text=col)
tree.column("URL", width=400)
tree.column("Title", width=300)
tree.column("Visits", width=80, anchor=CENTER)
tree.column("Last Visit", width=180, anchor=CENTER)

scrollbar = ttk.Scrollbar(table_frame, orient=VERTICAL, command=tree.yview)
tree.configure(yscroll=scrollbar.set)
scrollbar.pack(side=RIGHT, fill=Y)
tree.pack(side=LEFT, fill=BOTH, expand=True)

if __name__ == "__main__":
    root.mainloop()
