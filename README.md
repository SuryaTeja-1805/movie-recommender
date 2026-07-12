# OTT Content Analytics & Watchlist Dashboard

An **interactive Streamlit dashboard** that analyzes OTT (streaming) content
across **Netflix, Prime Video, Disney+, JioHotstar, Sony LIV and ZEE5**, and
lets you build, import and export a personal watchlist.

Built with **Python, Pandas, NumPy, Plotly, Matplotlib, Seaborn** and
**Streamlit**.

![tech](https://img.shields.io/badge/Streamlit-dashboard-ff4b4b)
![python](https://img.shields.io/badge/Python-3.9%2B-blue)

---

## What it does

### Interactive analytics (updates live with the sidebar filters)
- **Genre popularity** — which genres dominate the catalog
- **Content distribution** — Movies vs TV Shows
- **Release trends** — titles released per year
- **Platform-wise availability** — how much each platform carries
- **Language mix** — top languages across platforms
- **Average rating by platform**
- **Platform × Genre heatmap** — each platform's content mix / viewing-preference
  patterns
- **Top-rated titles** table

### Sidebar filters
Filter by **platform, type, genre, language and release-year range** — every
KPI, chart and table on the page recomputes instantly.

### Watchlist management
- Add titles straight from the catalog (metadata auto-filled)
- Remove titles
- **Export** to **CSV**, **Excel (.xlsx)** and **JSON** (download buttons)
- **Import** a watchlist by uploading a CSV / Excel / JSON file (merges,
  skipping duplicates)

### Classic charts
A dedicated **Matplotlib + Seaborn** tab (count plot + rating box plot) so the
project uses the full analytics stack alongside the interactive Plotly charts.

---

## Project structure

```text
OTT_Dashboard/
│── data/
│   └── ott_content.csv     # sample dataset (252 rows, 6 platforms)
│── watchlists/             # optional place to keep exported/imported files
│── app.py                  # the Streamlit dashboard (run this)
│── analysis.py             # data loading, cleaning & analytics (Pandas/NumPy)
│── charts.py               # Plotly (interactive) + Seaborn (static) charts
│── watchlist.py            # add/remove + CSV/Excel/JSON import & export
│── requirements.txt
└── README.md
```

---

## Dataset

`data/ott_content.csv` is a self-contained sample of **252 records** across the
six platforms. Columns:

| Column         | Meaning                                       |
|----------------|-----------------------------------------------|
| `show_id`      | Unique id                                     |
| `title`        | Title                                         |
| `type`         | `Movie` or `TV Show`                          |
| `genre`        | Drama, Comedy, Action, Mythology, …           |
| `platform`     | Netflix, Prime Video, Disney+, JioHotstar, Sony LIV, ZEE5 |
| `language`     | English, Hindi, Telugu, Tamil, Korean, …      |
| `country`      | Country of origin                             |
| `release_year` | Year released (2008–2024)                     |
| `rating`       | Maturity rating (`U`, `U/A 13+`, `TV-MA`, …)  |
| `duration`     | `120 min` for movies, `3 Seasons` for TV      |
| `imdb_rating`  | IMDb-style score (5.0–9.4)                     |

> The sample deliberately includes a couple of duplicate rows and a few blank
> cells; `analysis.clean_data()` removes duplicates, coerces numeric columns and
> fills gaps. **Swap in a real dataset** (e.g. a Kaggle OTT file) any time — keep
> the same column names, or adjust them in `analysis.py`.

---

## Setup & run

1. **Install dependencies** (a virtual environment is recommended):

   ```bash
   pip install -r requirements.txt
   ```

2. **Launch the dashboard** from inside this folder:

   ```bash
   cd OTT_Dashboard
   streamlit run app.py
   ```

3. Streamlit opens the app in your browser (usually
   <http://localhost:8501>). Use the **sidebar** to filter and the **tabs** to
   move between analytics, the catalog explorer, your watchlist and the Seaborn
   charts.

---

## Notes

- Data is loaded and cleaned once, then cached with `@st.cache_data`, so
  interactions stay fast.
- The watchlist lives in the browser session (`st.session_state`). Use the
  **Export** buttons to save it to disk and **Import** to reload it later.
- Plotly powers the interactive charts (hover, zoom, pan); Seaborn/Matplotlib
  provide the classic static charts.
