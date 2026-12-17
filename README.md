# Digital Forensics Browser Suite (DFBS)

A GUI-based **Browser History Extraction Tool** built in Python for Digital Forensics investigations. DFBS extracts browsing history from multiple browsers (**Chrome, Edge, Brave, and Firefox**), supports real-time searching/filtering, exports structured **CSV/JSON** reports, and visualizes browsing activity timelines.

---

## Team Members

- **Sagar** (`22BSCYS049`)
- **Bilal Ali** (`22BSCYS050`)
- **Abdul Raqeeb** (`22BSCYS002`)
- **Farman Ali** (`22BSCYS017`)

**Subject:** Digital Forensics  
**Project Type:** GUI-Based Browser History Extraction Tool

---

## Project Overview

Digital forensics involves recovering and analyzing digital artifacts to investigate cyber incidents. Web browsers store valuable user activity inside SQLite history databases (`History` for Chromium-based browsers and `places.sqlite` for Firefox).

### Objectives
- Extract browsing history across multiple browsers (**Chrome, Edge, Brave, Firefox**).
- Enable real-time search and filtering of URLs and page titles.
- Export extracted forensic artifacts in **CSV** and **JSON** formats for reporting.
- Visualize browsing activity over time using a timeline graph.

---

## Features

- **Multi-Browser Support:** Chrome, Edge, Brave, and Firefox
- **Dark-Mode GUI:** Built with `tkinter` and `ttk` for modern usability
- **Safe Extraction:** Uses `shutil` to copy SQLite databases before querying, avoiding *database locked* errors while browsers are running
- **Timestamp Conversion:** Converts Chromium WebKit timestamps to human-readable date/time
- **Real-Time Search/Filter:** Filter table rows instantly by URL or title
- **Structured Export:** Export filtered or full results to CSV and JSON
- **Timeline Visualization:** Plot browsing activity over time with `matplotlib`

---

## Tools & Python Modules Used

| Module | Purpose |
| :--- | :--- |
| `os` | Access file system paths and environment variables to locate browser databases |
| `shutil` | Safely copy browser history databases to avoid locked-file errors |
| `sqlite3` | Query SQLite history databases (`History` / `places.sqlite`) |
| `json` | Export extracted history in structured JSON format |
| `csv` | Export extracted history in CSV format for Excel/reporting |
| `datetime` / `timedelta` | Convert browser timestamps into human-readable date/time |
| `tkinter` / `ttk` | Build the dark-mode GUI window, dropdowns, buttons, and `Treeview` table |
| `filedialog` / `messagebox` | Save dialogs for CSV/JSON export and status/error alerts |
| `matplotlib.pyplot` | Plot browsing activity timeline graphs |

---

## Core Functions

1. `chrome_time_to_readable()` — Converts Chrome/Edge/Brave timestamps to human-readable `datetime`.
2. `find_firefox_history()` — Automatically locates the Firefox profile and `places.sqlite` database.
3. `extract_history(browser)` — Safely copies and queries the selected browser's history database and populates the GUI table.
4. `filter_table()` — Filters table entries in real time based on the search query.
5. `refresh_table()` — Updates the GUI `Treeview` table with extracted or filtered rows.
6. `export_csv()` — Saves table data in CSV format.
7. `export_json()` — Saves table data in JSON format.
8. `show_timeline()` — Plots browsing activity over time using `matplotlib`.

---

## Usage

1. Ensure Python 3 and `matplotlib` are installed:
   ```bash
   pip install matplotlib
   ```
2. Run the application:
   ```bash
   python src/dfbs_tool.py
   ```
3. Select a browser from the dropdown (`Chrome`, `Edge`, `Brave`, or `Firefox`) and click **Extract History**.
4. Use the search bar to filter URLs/titles, click **Timeline Graph** to visualize activity, or export via **Export CSV** / **Export JSON**.

---

## Repository Structure

```text
digital-forensics-browser-suite/
├── README.md
├── .gitignore
├── requirements.txt
├── src/
│   └── dfbs_tool.py
├── docs/
│   └── .gitkeep           # Place Open Ended LAB-16.pdf here
└── outputs/
    └── screenshots/
        └── .gitkeep       # Place GUI, search, timeline, and export screenshots here
```

> **Note:** Full source reference from the lab report: https://medium.com/@SaGarShahani/source-code-b377290c85eb
