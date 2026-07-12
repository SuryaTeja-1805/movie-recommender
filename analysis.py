"""
analysis.py
-----------
Data loading, cleaning and analytics for the OTT Analytics Dashboard.

Every function returns data (DataFrame / Series / number) instead of
printing, so the Streamlit layer (app.py) can decide how to display it.
"""

import os
import pandas as pd
import numpy as np

# Columns we expect in the dataset. Used to give friendly errors.
EXPECTED = ["title", "type", "genre", "platform", "language",
            "country", "release_year", "rating", "imdb_rating"]


def load_data(path):
    """Read the OTT dataset from CSV into a DataFrame."""
    if not os.path.exists(path):
        raise FileNotFoundError(f"Dataset not found at: {path}")
    df = pd.read_csv(path)
    return df


def clean_data(df):
    """Return a cleaned copy: no duplicates, sensible types, no NaN gaps.

    - drops fully duplicate rows
    - coerces release_year / imdb_rating to numbers
    - fills blank text fields with 'Unknown'
    - fills missing imdb_rating with the column median
    """
    df = df.drop_duplicates().copy()

    # Numeric coercion (blank strings -> NaN -> handled below).
    df["release_year"] = pd.to_numeric(df["release_year"], errors="coerce")
    df["imdb_rating"] = pd.to_numeric(df["imdb_rating"], errors="coerce")

    # Fill missing ratings with the median so charts/metrics stay usable.
    median_rating = df["imdb_rating"].median()
    df["imdb_rating"] = df["imdb_rating"].fillna(round(median_rating, 1))

    # Fill blank / missing text columns.
    for col in ["genre", "platform", "language", "country", "rating", "type"]:
        if col in df.columns:
            df[col] = df[col].replace("", np.nan).fillna("Unknown")

    # Drop rows with no usable release year, then make it an int.
    df = df.dropna(subset=["release_year"])
    df["release_year"] = df["release_year"].astype(int)

    return df.reset_index(drop=True)


# --------------------------------------------------------------------- #
# Headline KPI numbers
# --------------------------------------------------------------------- #
def kpis(df):
    """Return a dict of headline numbers for the metric row."""
    total = len(df)
    movies = int((df["type"] == "Movie").sum())
    shows = int((df["type"] == "TV Show").sum())
    return {
        "total_titles": total,
        "movies": movies,
        "tv_shows": shows,
        "platforms": df["platform"].nunique(),
        "genres": df["genre"].nunique(),
        "avg_rating": round(df["imdb_rating"].mean(), 2) if total else 0.0,
    }


# --------------------------------------------------------------------- #
# Aggregations (each returns a tidy DataFrame ready for charting)
# --------------------------------------------------------------------- #
def genre_counts(df):
    return (df["genre"].value_counts()
            .rename_axis("genre").reset_index(name="count"))


def type_counts(df):
    return (df["type"].value_counts()
            .rename_axis("type").reset_index(name="count"))


def platform_counts(df):
    return (df["platform"].value_counts()
            .rename_axis("platform").reset_index(name="count"))


def language_counts(df, top=10):
    return (df["language"].value_counts().head(top)
            .rename_axis("language").reset_index(name="count"))


def year_trend(df):
    return (df["release_year"].value_counts().sort_index()
            .rename_axis("release_year").reset_index(name="count"))


def top_rated(df, n=10):
    """Top `n` titles by IMDb rating."""
    cols = ["title", "type", "genre", "platform", "release_year", "imdb_rating"]
    return (df.sort_values("imdb_rating", ascending=False)
              .head(n)[cols].reset_index(drop=True))


def platform_genre_matrix(df):
    """Pivot table of counts: rows = platform, cols = genre.

    Used for the heatmap that reveals each platform's content mix
    (i.e. viewing-preference / availability patterns).
    """
    return pd.crosstab(df["platform"], df["genre"])


def avg_rating_by_platform(df):
    return (df.groupby("platform")["imdb_rating"].mean()
              .round(2).sort_values(ascending=False)
              .rename_axis("platform").reset_index(name="avg_rating"))


# --------------------------------------------------------------------- #
# Filtering helper used by the sidebar
# --------------------------------------------------------------------- #
def apply_filters(df, platforms=None, types=None, genres=None,
                  languages=None, year_range=None):
    """Return a filtered view of the dataframe based on sidebar choices."""
    out = df
    if platforms:
        out = out[out["platform"].isin(platforms)]
    if types:
        out = out[out["type"].isin(types)]
    if genres:
        out = out[out["genre"].isin(genres)]
    if languages:
        out = out[out["language"].isin(languages)]
    if year_range:
        lo, hi = year_range
        out = out[(out["release_year"] >= lo) & (out["release_year"] <= hi)]
    return out
