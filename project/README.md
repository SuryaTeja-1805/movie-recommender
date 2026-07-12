# OTT Content Analysis and Watchlist Management System

A simple, **beginner-friendly Python project** that analyzes OTT (streaming
platform) content and lets you manage a personal watchlist — all from a
menu-driven console. No web app, no machine learning, no databases.

Built with **Python, Pandas, NumPy, Matplotlib, Seaborn** and **OpenPyXL**.

---

## Features

### 1. Dataset Analysis
- Load the OTT dataset
- Display the first 10 records
- Display dataset information (rows, columns, data types, summary stats)
- Check for missing values
- Remove duplicate records
- Count Movies vs TV Shows
- Count content by platform
- Count content by genre
- Count content by release year
- Show top-rated genres (by average IMDb rating)
- Search content by title

### 2. Watchlist Management
- Add a title
- Remove a title
- View the watchlist
- Search the watchlist
- Save to **CSV**, **Excel (.xlsx)** and **JSON**
- Load from CSV / Excel / JSON (format detected automatically)

### 3. Data Visualization
- **Bar chart** — content count by genre
- **Pie chart** — Movies vs TV Shows
- **Line chart** — content released per year
- **Bar chart** — content count by platform

---

## Project Structure

```text
OTT_Project/
│── dataset/
│   └── ott_content.csv        # sample dataset (92 records)
│
│── watchlists/                # your saved watchlists land here
│   ├── watchlist.csv
│   ├── watchlist.xlsx
│   └── watchlist.json
│
│── main.py                    # menu-driven console app (run this)
│── analysis.py                # dataset analysis functions
│── watchlist.py               # watchlist management (Watchlist class)
│── visualization.py           # the four charts
│── requirements.txt
└── README.md
```

---

## Dataset

`dataset/ott_content.csv` is a self-contained sample with 92 records and
these columns:

| Column        | Meaning                                   |
|---------------|-------------------------------------------|
| `show_id`     | Unique id (e.g. `s1`)                      |
| `type`        | `Movie` or `TV Show`                       |
| `title`       | Title of the content                       |
| `director`    | Director's name                            |
| `country`     | Country of origin                          |
| `release_year`| Year released                              |
| `rating`      | Maturity rating (e.g. `PG-13`, `TV-MA`)    |
| `duration`    | `120 min` for movies, `3 Seasons` for TV   |
| `genre`       | Genre (Drama, Comedy, Action, …)           |
| `platform`    | Netflix, Prime Video, Disney+, Hulu, HBO Max |
| `imdb_rating` | IMDb-style score (5.2 – 9.3)               |

> The sample intentionally contains a few duplicate rows and blank cells so
> that the "Check missing values" and "Remove duplicates" features have real
> work to do. Swap in your own OTT CSV any time — just keep the same column
> names (or edit them in `analysis.py`).

---

## Setup & Run

1. **Install the requirements** (ideally in a virtual environment):

   ```bash
   pip install -r requirements.txt
   ```

2. **Run the app** from inside the `OTT_Project` folder:

   ```bash
   cd OTT_Project
   python main.py
   ```

3. Use the number keys to move through the menus. Choose `0` to go back or
   exit.

> **Charts:** each visualization opens in its own window. Close the window to
> return to the menu.

---

## Notes for Beginners

- The code is split into small modules so each file does one job:
  - `analysis.py` → all the number crunching
  - `watchlist.py` → the personal watchlist (a small class)
  - `visualization.py` → the charts
  - `main.py` → glues it together with menus
- Every function has a short docstring and inline comments explaining what it
  does.
- Nothing is destructive: your watchlist is only written when you choose one
  of the "Save" options.

Happy watching! 🎬
