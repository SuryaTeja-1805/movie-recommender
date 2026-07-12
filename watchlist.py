"""
watchlist.py
------------
Watchlist logic for the dashboard.

The watchlist lives in Streamlit's session state as a list of dicts.
These helpers keep all the add / remove / export / import logic in one
place so app.py stays readable.

Export functions return **bytes** (ready for st.download_button) and the
import function accepts an uploaded file object from st.file_uploader.
"""

import io
import json
import pandas as pd

COLUMNS = ["title", "type", "genre", "platform"]


# --------------------------------------------------------------------- #
# In-memory operations (operate on a list of dicts)
# --------------------------------------------------------------------- #
def add_item(items, title, ctype="", genre="", platform=""):
    """Add an entry. Returns (new_list, message)."""
    title = str(title).strip()
    if not title:
        return items, ("error", "Title cannot be empty.")
    if any(i["title"].lower() == title.lower() for i in items):
        return items, ("warning", f"'{title}' is already in your watchlist.")
    items = items + [{
        "title": title,
        "type": str(ctype).strip(),
        "genre": str(genre).strip(),
        "platform": str(platform).strip(),
    }]
    return items, ("success", f"Added '{title}' to your watchlist.")


def remove_item(items, title):
    """Remove an entry by title (case-insensitive). Returns (new_list, msg)."""
    title = str(title).strip().lower()
    kept = [i for i in items if i["title"].lower() != title]
    if len(kept) == len(items):
        return items, ("warning", f"'{title}' was not found.")
    return kept, ("success", f"Removed '{title}' from your watchlist.")


def to_dataframe(items):
    """Return the watchlist as a DataFrame with a stable column order."""
    return pd.DataFrame(items, columns=COLUMNS)


# --------------------------------------------------------------------- #
# Exporting -> bytes for st.download_button
# --------------------------------------------------------------------- #
def to_csv_bytes(items):
    return to_dataframe(items).to_csv(index=False).encode("utf-8")


def to_excel_bytes(items):
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        to_dataframe(items).to_excel(writer, index=False, sheet_name="Watchlist")
    return buffer.getvalue()


def to_json_bytes(items):
    return json.dumps(items, indent=2).encode("utf-8")


# --------------------------------------------------------------------- #
# Importing <- uploaded file (CSV / Excel / JSON)
# --------------------------------------------------------------------- #
def from_upload(uploaded_file):
    """Parse an uploaded watchlist file. Returns (items, message)."""
    name = uploaded_file.name.lower()
    try:
        if name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        elif name.endswith((".xlsx", ".xls")):
            df = pd.read_excel(uploaded_file, engine="openpyxl")
        elif name.endswith(".json"):
            df = pd.read_json(uploaded_file)
        else:
            return None, ("error", f"Unsupported file type: {name}")
    except Exception as exc:                       # keep it friendly
        return None, ("error", f"Could not read file: {exc}")

    # Keep only known columns; fill any that are missing.
    for col in COLUMNS:
        if col not in df.columns:
            df[col] = ""
    df = df[COLUMNS].fillna("")
    items = df.to_dict(orient="records")
    return items, ("success", f"Imported {len(items)} item(s) from {uploaded_file.name}.")
