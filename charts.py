"""
charts.py
---------
Chart builders for the dashboard.

- Interactive charts use **Plotly Express** (hover, zoom, pan) and are the
  primary visual layer of the dashboard.
- A couple of classic **Matplotlib + Seaborn** charts are also provided so
  the project uses the full analytics stack; these are rendered as static
  images via st.pyplot().

Every function takes an already-aggregated / filtered DataFrame from
analysis.py and returns a figure object.
"""

import matplotlib
matplotlib.use("Agg")          # safe, non-GUI backend for Streamlit
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

import analysis

# Shared colour sequence so the whole dashboard feels like one system.
SEQ = px.colors.qualitative.Bold
sns.set_theme(style="whitegrid")


# --------------------------------------------------------------------- #
# Interactive Plotly charts
# --------------------------------------------------------------------- #
def genre_bar(df):
    data = analysis.genre_counts(df)
    fig = px.bar(data, x="count", y="genre", orientation="h",
                 color="count", color_continuous_scale="Viridis",
                 title="Genre Popularity")
    fig.update_layout(yaxis={"categoryorder": "total ascending"},
                      coloraxis_showscale=False, height=460)
    return fig


def type_pie(df):
    data = analysis.type_counts(df)
    fig = px.pie(data, names="type", values="count", hole=0.45,
                 color_discrete_sequence=SEQ,
                 title="Movies vs TV Shows")
    fig.update_traces(textinfo="percent+label")
    fig.update_layout(height=460)
    return fig


def platform_bar(df):
    data = analysis.platform_counts(df)
    fig = px.bar(data, x="platform", y="count", color="platform",
                 color_discrete_sequence=SEQ,
                 title="Content Availability by Platform")
    fig.update_layout(showlegend=False, height=440,
                      xaxis_title="", yaxis_title="Titles")
    return fig


def year_line(df):
    data = analysis.year_trend(df)
    fig = px.line(data, x="release_year", y="count", markers=True,
                  title="Release Trend Over Time")
    fig.update_traces(line_color="#2a9d8f")
    fig.update_layout(height=440, xaxis_title="Release Year",
                      yaxis_title="Titles Released")
    return fig


def language_bar(df):
    data = analysis.language_counts(df)
    fig = px.bar(data, x="count", y="language", orientation="h",
                 color="count", color_continuous_scale="Magma",
                 title="Top Languages")
    fig.update_layout(yaxis={"categoryorder": "total ascending"},
                      coloraxis_showscale=False, height=440)
    return fig


def platform_genre_heatmap(df):
    matrix = analysis.platform_genre_matrix(df)
    fig = px.imshow(matrix, text_auto=True, aspect="auto",
                    color_continuous_scale="Blues",
                    labels=dict(x="Genre", y="Platform", color="Titles"),
                    title="Platform x Genre Content Mix")
    fig.update_layout(height=480)
    return fig


def rating_by_platform_bar(df):
    data = analysis.avg_rating_by_platform(df)
    fig = px.bar(data, x="platform", y="avg_rating", color="avg_rating",
                 color_continuous_scale="Tealgrn",
                 title="Average IMDb Rating by Platform")
    fig.update_layout(coloraxis_showscale=False, height=440,
                      xaxis_title="", yaxis_title="Avg IMDb rating")
    return fig


# --------------------------------------------------------------------- #
# Classic Matplotlib / Seaborn charts (returned as Figure objects)
# --------------------------------------------------------------------- #
def sns_genre_countplot(df):
    """Seaborn count plot of genres (static)."""
    fig, ax = plt.subplots(figsize=(9, 5))
    order = df["genre"].value_counts().index
    sns.countplot(data=df, y="genre", order=order, hue="genre",
                  palette="viridis", legend=False, ax=ax)
    ax.set_title("Genre Distribution (Seaborn)")
    ax.set_xlabel("Number of Titles")
    ax.set_ylabel("Genre")
    fig.tight_layout()
    return fig


def sns_rating_box(df):
    """Seaborn box plot of IMDb rating spread per platform (static)."""
    fig, ax = plt.subplots(figsize=(9, 5))
    sns.boxplot(data=df, x="platform", y="imdb_rating", hue="platform",
                palette="mako", legend=False, ax=ax)
    ax.set_title("IMDb Rating Spread by Platform (Seaborn)")
    ax.set_xlabel("")
    ax.set_ylabel("IMDb rating")
    plt.setp(ax.get_xticklabels(), rotation=20, ha="right")
    fig.tight_layout()
    return fig
