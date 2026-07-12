"""
watchlist.py
------------
A simple personal Watchlist Management System.

The watchlist is stored internally as a list of dictionaries and can be
saved to / loaded from CSV, Excel (.xlsx) and JSON files using Pandas.
"""

import os
import pandas as pd

# Columns every watchlist entry uses.
COLUMNS = ["title", "type", "genre", "platform"]


class Watchlist:
    """Holds the user's personal list of movies / TV shows to watch."""

    def __init__(self):
        # Each item is a dict with the keys in COLUMNS.
        self.items = []

    # ------------------------------------------------------------------ #
    # Core operations
    # ------------------------------------------------------------------ #
    def add(self, title, ctype="", genre="", platform=""):
        """Add a title to the watchlist (skips exact duplicate titles)."""
        title = str(title).strip()
        if not title:
            print("[!] Title cannot be empty.")
            return
        if any(item["title"].lower() == title.lower() for item in self.items):
            print(f"[!] '{title}' is already in your watchlist.")
            return
        self.items.append({
            "title": title,
            "type": str(ctype).strip(),
            "genre": str(genre).strip(),
            "platform": str(platform).strip(),
        })
        print(f"[OK] Added '{title}' to your watchlist.")

    def remove(self, title):
        """Remove a title from the watchlist (case-insensitive match)."""
        title = str(title).strip().lower()
        for item in self.items:
            if item["title"].lower() == title:
                self.items.remove(item)
                print(f"[OK] Removed '{item['title']}' from your watchlist.")
                return
        print(f"[!] '{title}' was not found in your watchlist.")

    def view(self):
        """Print the whole watchlist in a readable table."""
        print(f"\n--- Your Watchlist ({len(self.items)} item(s)) ---")
        if not self.items:
            print("  Your watchlist is empty.")
            return
        df = pd.DataFrame(self.items, columns=COLUMNS)
        df.index = df.index + 1  # 1-based numbering for humans
        print(df.to_string())

    def search(self, keyword):
        """Search the watchlist for titles containing `keyword`."""
        keyword = str(keyword).strip().lower()
        matches = [i for i in self.items if keyword in i["title"].lower()]
        print(f"\n--- Watchlist search for '{keyword}' ({len(matches)} found) ---")
        if not matches:
            print("  No matching titles.")
            return matches
        df = pd.DataFrame(matches, columns=COLUMNS)
        df.index = df.index + 1
        print(df.to_string())
        return matches

    # ------------------------------------------------------------------ #
    # Saving
    # ------------------------------------------------------------------ #
    def _as_dataframe(self):
        return pd.DataFrame(self.items, columns=COLUMNS)

    def save_csv(self, path):
        self._ensure_dir(path)
        self._as_dataframe().to_csv(path, index=False)
        print(f"[OK] Watchlist saved to CSV: {path}")

    def save_excel(self, path):
        self._ensure_dir(path)
        # Requires the openpyxl engine (see requirements.txt).
        self._as_dataframe().to_excel(path, index=False, engine="openpyxl")
        print(f"[OK] Watchlist saved to Excel: {path}")

    def save_json(self, path):
        self._ensure_dir(path)
        self._as_dataframe().to_json(path, orient="records", indent=2)
        print(f"[OK] Watchlist saved to JSON: {path}")

    # ------------------------------------------------------------------ #
    # Loading  (auto-detects format from the file extension)
    # ------------------------------------------------------------------ #
    def load(self, path):
        """Load a watchlist from a .csv, .xlsx or .json file."""
        if not os.path.exists(path):
            print(f"[!] File not found: {path}")
            return
        ext = os.path.splitext(path)[1].lower()
        try:
            if ext == ".csv":
                df = pd.read_csv(path)
            elif ext in (".xlsx", ".xls"):
                df = pd.read_excel(path, engine="openpyxl")
            elif ext == ".json":
                df = pd.read_json(path)
            else:
                print(f"[!] Unsupported file type: {ext}")
                return
        except Exception as exc:  # keep it beginner-friendly, no crash
            print(f"[!] Could not load file: {exc}")
            return

        # Keep only the columns we know about; fill any missing ones.
        for col in COLUMNS:
            if col not in df.columns:
                df[col] = ""
        df = df[COLUMNS].fillna("")
        self.items = df.to_dict(orient="records")
        print(f"[OK] Loaded {len(self.items)} item(s) from {os.path.basename(path)}")

    # ------------------------------------------------------------------ #
    # Helper
    # ------------------------------------------------------------------ #
    @staticmethod
    def _ensure_dir(path):
        """Create the parent folder if it does not exist yet."""
        folder = os.path.dirname(path)
        if folder and not os.path.exists(folder):
            os.makedirs(folder, exist_ok=True)
