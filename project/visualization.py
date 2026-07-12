"""
visualization.py
----------------
Four simple charts built with Matplotlib and Seaborn:

  1. Bar chart  - content count by genre
  2. Pie chart  - Movies vs TV Shows
  3. Line chart - content released per year
  4. Bar chart  - content count by platform

Each function opens a chart window (plt.show()). Close the window to
return to the menu.
"""

import matplotlib.pyplot as plt
import seaborn as sns

# A clean default look for all charts.
sns.set_theme(style="whitegrid")


def bar_genres(df):
    """Bar chart of how many titles belong to each genre."""
    counts = df["genre"].value_counts()
    plt.figure(figsize=(10, 6))
    sns.barplot(x=counts.values, y=counts.index, hue=counts.index,
                palette="viridis", legend=False)
    plt.title("Content Count by Genre")
    plt.xlabel("Number of Titles")
    plt.ylabel("Genre")
    plt.tight_layout()
    plt.show()


def pie_type(df):
    """Pie chart of the Movies vs TV Shows split."""
    counts = df["type"].value_counts()
    plt.figure(figsize=(7, 7))
    plt.pie(counts.values, labels=counts.index, autopct="%1.1f%%",
            startangle=90, colors=sns.color_palette("pastel"))
    plt.title("Movies vs TV Shows")
    plt.axis("equal")  # keeps the pie a circle
    plt.tight_layout()
    plt.show()


def line_years(df):
    """Line chart of how many titles were released each year."""
    counts = df["release_year"].value_counts().sort_index()
    plt.figure(figsize=(10, 6))
    plt.plot(counts.index, counts.values, marker="o", color="#2a9d8f")
    plt.title("Content Released per Year")
    plt.xlabel("Release Year")
    plt.ylabel("Number of Titles")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()


def bar_platform(df):
    """Bar chart of how much content each platform has."""
    counts = df["platform"].value_counts()
    plt.figure(figsize=(10, 6))
    sns.barplot(x=counts.index, y=counts.values, hue=counts.index,
                palette="mako", legend=False)
    plt.title("Content Count by Platform")
    plt.xlabel("Platform")
    plt.ylabel("Number of Titles")
    plt.tight_layout()
    plt.show()
