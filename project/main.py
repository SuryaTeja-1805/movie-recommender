"""
main.py
-------
Menu-driven console interface for the
OTT Content Analysis and Watchlist Management System.

Run with:   python main.py
"""

import os

import analysis
import visualization
from watchlist import Watchlist

# ---------------------------------------------------------------------- #
# File paths (relative to this file, so it works from any folder)
# ---------------------------------------------------------------------- #
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATASET_PATH = os.path.join(BASE_DIR, "dataset", "ott_content.csv")
WATCHLIST_DIR = os.path.join(BASE_DIR, "watchlists")


# ---------------------------------------------------------------------- #
# Small input helpers
# ---------------------------------------------------------------------- #
def ask(prompt):
    """Read a line of text from the user."""
    return input(prompt).strip()


def pause():
    input("\nPress Enter to continue...")


# ---------------------------------------------------------------------- #
# Sub-menu: Dataset Analysis
# ---------------------------------------------------------------------- #
def analysis_menu(state):
    while True:
        print("""
========== DATASET ANALYSIS ==========
 1. Display first 10 records
 2. Display dataset information
 3. Check missing values
 4. Remove duplicate records
 5. Count Movies vs TV Shows
 6. Count content by platform
 7. Count content by genre
 8. Count content by release year
 9. Top-rated genres (by IMDb rating)
10. Search content by title
 0. Back to main menu
======================================""")
        choice = ask("Choose an option: ")
        df = state["df"]

        if choice == "1":
            analysis.show_head(df, 10)
        elif choice == "2":
            analysis.show_info(df)
        elif choice == "3":
            analysis.check_missing(df)
        elif choice == "4":
            state["df"] = analysis.remove_duplicates(df)
        elif choice == "5":
            analysis.count_type(df)
        elif choice == "6":
            analysis.count_by_platform(df)
        elif choice == "7":
            analysis.count_by_genre(df)
        elif choice == "8":
            analysis.count_by_year(df)
        elif choice == "9":
            analysis.top_rated_genres(df)
        elif choice == "10":
            keyword = ask("Enter a title (or part of it) to search: ")
            analysis.search_by_title(df, keyword)
        elif choice == "0":
            return
        else:
            print("[!] Invalid option, please try again.")
        pause()


# ---------------------------------------------------------------------- #
# Sub-menu: Watchlist Management
# ---------------------------------------------------------------------- #
def watchlist_menu(state):
    wl = state["watchlist"]
    while True:
        print("""
========== WATCHLIST MANAGEMENT ==========
 1. Add a title
 2. Remove a title
 3. View watchlist
 4. Search watchlist
 5. Save watchlist to CSV
 6. Save watchlist to Excel
 7. Save watchlist to JSON
 8. Load watchlist from file (CSV/Excel/JSON)
 0. Back to main menu
==========================================""")
        choice = ask("Choose an option: ")

        if choice == "1":
            title = ask("Title: ")
            ctype = ask("Type (Movie / TV Show) [optional]: ")
            genre = ask("Genre [optional]: ")
            platform = ask("Platform [optional]: ")
            wl.add(title, ctype, genre, platform)
        elif choice == "2":
            wl.remove(ask("Title to remove: "))
        elif choice == "3":
            wl.view()
        elif choice == "4":
            wl.search(ask("Search keyword: "))
        elif choice == "5":
            wl.save_csv(os.path.join(WATCHLIST_DIR, "watchlist.csv"))
        elif choice == "6":
            wl.save_excel(os.path.join(WATCHLIST_DIR, "watchlist.xlsx"))
        elif choice == "7":
            wl.save_json(os.path.join(WATCHLIST_DIR, "watchlist.json"))
        elif choice == "8":
            name = ask("File name inside 'watchlists/' "
                       "(e.g. watchlist.csv): ")
            wl.load(os.path.join(WATCHLIST_DIR, name))
        elif choice == "0":
            return
        else:
            print("[!] Invalid option, please try again.")
        pause()


# ---------------------------------------------------------------------- #
# Sub-menu: Data Visualization
# ---------------------------------------------------------------------- #
def visualization_menu(state):
    while True:
        print("""
========== DATA VISUALIZATION ==========
 1. Bar chart  - content by genre
 2. Pie chart  - Movies vs TV Shows
 3. Line chart - content per release year
 4. Bar chart  - content by platform
 0. Back to main menu
========================================""")
        choice = ask("Choose an option: ")
        df = state["df"]

        if choice == "1":
            visualization.bar_genres(df)
        elif choice == "2":
            visualization.pie_type(df)
        elif choice == "3":
            visualization.line_years(df)
        elif choice == "4":
            visualization.bar_platform(df)
        elif choice == "0":
            return
        else:
            print("[!] Invalid option, please try again.")


# ---------------------------------------------------------------------- #
# Main menu
# ---------------------------------------------------------------------- #
def main():
    print("=" * 50)
    print(" OTT Content Analysis & Watchlist Management System")
    print("=" * 50)

    df = analysis.load_data(DATASET_PATH)
    if df is None:
        print("Cannot continue without a dataset. Exiting.")
        return

    # Shared state so changes (like removing duplicates) persist across menus.
    state = {"df": df, "watchlist": Watchlist()}

    while True:
        print("""
================ MAIN MENU ================
 1. Dataset Analysis
 2. Watchlist Management
 3. Data Visualization
 0. Exit
==========================================""")
        choice = ask("Choose an option: ")

        if choice == "1":
            analysis_menu(state)
        elif choice == "2":
            watchlist_menu(state)
        elif choice == "3":
            visualization_menu(state)
        elif choice == "0":
            print("Goodbye! Happy watching.")
            break
        else:
            print("[!] Invalid option, please try again.")


if __name__ == "__main__":
    main()
