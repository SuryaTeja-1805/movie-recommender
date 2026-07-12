"""
analysis.py
-----------
Dataset analysis functions for the OTT Content Analysis project.

Everything here uses Pandas / NumPy and simply returns or prints
easy-to-read information. No web code, no machine learning.
"""

import os
import pandas as pd
import numpy as np


def load_data(path):
    """Read the OTT dataset from a CSV file and return a DataFrame.

    Returns None if the file does not exist so the caller can show
    a friendly message instead of crashing.
    """
    if not os.path.exists(path):
        print(f"[!] Dataset not found at: {path}")
        return None
    df = pd.read_csv(path)
    print(f"[OK] Loaded {len(df)} records from {os.path.basename(path)}")
    return df


def show_head(df, n=10):
    """Display the first `n` records of the dataset."""
    print(f"\n--- First {n} records ---")
    print(df.head(n).to_string(index=False))


def show_info(df):
    """Display basic information about the dataset."""
    print("\n--- Dataset information ---")
    print(f"Rows    : {df.shape[0]}")
    print(f"Columns : {df.shape[1]}")
    print("\nColumn names and data types:")
    for col in df.columns:
        print(f"  {col:<14} -> {df[col].dtype}")
    print("\nSummary statistics (numeric columns):")
    print(df.describe(include=[np.number]).to_string())


def check_missing(df):
    """Show how many missing values each column has."""
    print("\n--- Missing values per column ---")
    missing = df.isnull().sum()
    total_missing = int(missing.sum())
    for col, count in missing.items():
        flag = "  <-- has missing" if count > 0 else ""
        print(f"  {col:<14}: {count}{flag}")
    print(f"\nTotal missing values: {total_missing}")
    return missing


def remove_duplicates(df):
    """Remove duplicate rows and return the cleaned DataFrame."""
    before = len(df)
    cleaned = df.drop_duplicates().reset_index(drop=True)
    removed = before - len(cleaned)
    print(f"\n[OK] Removed {removed} duplicate record(s). "
          f"Rows: {before} -> {len(cleaned)}")
    return cleaned


def count_type(df):
    """Count Movies vs TV Shows."""
    print("\n--- Movies vs TV Shows ---")
    counts = df["type"].value_counts()
    for label, count in counts.items():
        print(f"  {label:<10}: {count}")
    return counts


def count_by_platform(df):
    """Count how much content each platform has."""
    print("\n--- Content count by platform ---")
    counts = df["platform"].value_counts()
    for label, count in counts.items():
        print(f"  {label:<14}: {count}")
    return counts


def count_by_genre(df):
    """Count how much content there is per genre."""
    print("\n--- Content count by genre ---")
    counts = df["genre"].value_counts()
    for label, count in counts.items():
        print(f"  {label:<14}: {count}")
    return counts


def count_by_year(df):
    """Count how much content was released each year."""
    print("\n--- Content count by release year ---")
    counts = df["release_year"].value_counts().sort_index()
    for year, count in counts.items():
        print(f"  {year}: {count}")
    return counts


def top_rated_genres(df, n=5):
    """Show the top `n` genres by average IMDb rating.

    Only runs if the dataset has an 'imdb_rating' column.
    """
    if "imdb_rating" not in df.columns:
        print("\n[!] No 'imdb_rating' column found - cannot rank genres.")
        return None
    print(f"\n--- Top {n} genres by average IMDb rating ---")
    ratings = pd.to_numeric(df["imdb_rating"], errors="coerce")
    avg = (df.assign(imdb_rating=ratings)
             .groupby("genre")["imdb_rating"]
             .mean()
             .sort_values(ascending=False)
             .head(n))
    for genre, score in avg.items():
        print(f"  {genre:<14}: {score:.2f}")
    return avg


def search_by_title(df, keyword):
    """Search the dataset for titles containing `keyword` (case-insensitive)."""
    keyword = str(keyword).strip()
    matches = df[df["title"].str.contains(keyword, case=False, na=False)]
    print(f"\n--- Search results for '{keyword}' ({len(matches)} found) ---")
    if matches.empty:
        print("  No matching titles.")
    else:
        cols = ["title", "type", "genre", "platform", "release_year"]
        print(matches[cols].to_string(index=False))
    return matches
