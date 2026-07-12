"""
app.py
------
OTT Content Analytics & Watchlist Dashboard (Streamlit).

Run with:
    streamlit run app.py

Structure:
    - Sidebar: interactive filters (platform / type / genre / language / year)
    - KPI row: headline numbers for the current filter
    - Tabs:
        Overview  -> the core interactive Plotly charts
        Explorer  -> searchable, filterable content table
        Watchlist -> add / remove / import / export (CSV, Excel, JSON)
        Seaborn   -> classic Matplotlib + Seaborn static charts
"""

import os
import streamlit as st

import analysis
import charts
import watchlist as wl

# --------------------------------------------------------------------- #
# Page + data setup
# --------------------------------------------------------------------- #
st.set_page_config(page_title="OTT Analytics Dashboard",
                   page_icon="🎬", layout="wide")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATASET_PATH = os.path.join(BASE_DIR, "data", "ott_content.csv")


@st.cache_data(show_spinner=False)
def get_data(path):
    """Load and clean the dataset once, then cache it."""
    raw = analysis.load_data(path)
    clean = analysis.clean_data(raw)
    return raw, clean


try:
    raw_df, df = get_data(DATASET_PATH)
except FileNotFoundError as exc:
    st.error(f"{exc}\n\nMake sure `data/ott_content.csv` exists.")
    st.stop()

# Persistent watchlist across reruns.
if "watchlist" not in st.session_state:
    st.session_state.watchlist = []


# --------------------------------------------------------------------- #
# Sidebar filters
# --------------------------------------------------------------------- #
st.sidebar.title("🎬 OTT Dashboard")
st.sidebar.caption("Filter the catalog — every chart and metric updates live.")

all_platforms = sorted(df["platform"].unique())
all_types = sorted(df["type"].unique())
all_genres = sorted(df["genre"].unique())
all_langs = sorted(df["language"].unique())
year_min, year_max = int(df["release_year"].min()), int(df["release_year"].max())

sel_platforms = st.sidebar.multiselect("Platform", all_platforms, default=all_platforms)
sel_types = st.sidebar.multiselect("Type", all_types, default=all_types)
sel_genres = st.sidebar.multiselect("Genre", all_genres, default=[])
sel_langs = st.sidebar.multiselect("Language", all_langs, default=[])
sel_years = st.sidebar.slider("Release year", year_min, year_max,
                              (year_min, year_max))

fdf = analysis.apply_filters(
    df,
    platforms=sel_platforms or None,
    types=sel_types or None,
    genres=sel_genres or None,
    languages=sel_langs or None,
    year_range=sel_years,
)

st.sidebar.markdown("---")
st.sidebar.metric("Titles in view", f"{len(fdf)} / {len(df)}")
if st.sidebar.button("Reset filters"):
    st.rerun()

# --------------------------------------------------------------------- #
# Header + KPI row
# --------------------------------------------------------------------- #
st.title("OTT Content Analytics & Watchlist")
st.caption("Analyze content across Netflix, Prime Video, Disney+, "
           "JioHotstar, Sony LIV and ZEE5 — then build your watchlist.")

if fdf.empty:
    st.warning("No titles match the current filters. Widen your selection.")
    st.stop()

k = analysis.kpis(fdf)
c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Total titles", k["total_titles"])
c2.metric("Movies", k["movies"])
c3.metric("TV shows", k["tv_shows"])
c4.metric("Platforms", k["platforms"])
c5.metric("Avg IMDb", k["avg_rating"])

tab_overview, tab_explorer, tab_watch, tab_seaborn = st.tabs(
    ["📊 Overview", "🔎 Explorer", "⭐ Watchlist", "📈 Seaborn"]
)

# --------------------------------------------------------------------- #
# Tab 1: Overview (interactive Plotly charts)
# --------------------------------------------------------------------- #
with tab_overview:
    row1a, row1b = st.columns(2)
    row1a.plotly_chart(charts.genre_bar(fdf), width="stretch")
    row1b.plotly_chart(charts.type_pie(fdf), width="stretch")

    row2a, row2b = st.columns(2)
    row2a.plotly_chart(charts.platform_bar(fdf), width="stretch")
    row2b.plotly_chart(charts.year_line(fdf), width="stretch")

    row3a, row3b = st.columns(2)
    row3a.plotly_chart(charts.language_bar(fdf), width="stretch")
    row3b.plotly_chart(charts.rating_by_platform_bar(fdf), width="stretch")

    st.plotly_chart(charts.platform_genre_heatmap(fdf), width="stretch")

    st.subheader("Top-rated titles")
    st.dataframe(analysis.top_rated(fdf, 10), width="stretch",
                 hide_index=True)

# --------------------------------------------------------------------- #
# Tab 2: Explorer (searchable table)
# --------------------------------------------------------------------- #
with tab_explorer:
    st.subheader("Browse the catalog")
    query = st.text_input("Search titles", placeholder="Type part of a title...")
    view = fdf
    if query:
        view = view[view["title"].str.contains(query, case=False, na=False)]
    st.write(f"Showing **{len(view)}** title(s).")
    st.dataframe(
        view[["title", "type", "genre", "platform", "language",
              "release_year", "rating", "imdb_rating"]],
        width="stretch", hide_index=True,
    )

# --------------------------------------------------------------------- #
# Tab 3: Watchlist (add / remove / import / export)
# --------------------------------------------------------------------- #
with tab_watch:
    st.subheader("Your watchlist")

    add_col, rm_col = st.columns(2)

    # --- Add from the catalog ---
    with add_col:
        st.markdown("**Add a title from the catalog**")
        choices = sorted(df["title"].unique())
        pick = st.selectbox("Choose a title", choices, key="add_pick")
        if st.button("➕ Add to watchlist"):
            row = df[df["title"] == pick].iloc[0]
            st.session_state.watchlist, msg = wl.add_item(
                st.session_state.watchlist, row["title"], row["type"],
                row["genre"], row["platform"])
            getattr(st, msg[0])(msg[1])

    # --- Remove ---
    with rm_col:
        st.markdown("**Remove a title**")
        current_titles = [i["title"] for i in st.session_state.watchlist]
        if current_titles:
            drop = st.selectbox("Choose a title to remove", current_titles,
                                key="rm_pick")
            if st.button("🗑️ Remove"):
                st.session_state.watchlist, msg = wl.remove_item(
                    st.session_state.watchlist, drop)
                getattr(st, msg[0])(msg[1])
        else:
            st.caption("Your watchlist is empty.")

    st.markdown("---")

    # --- Current watchlist table ---
    items = st.session_state.watchlist
    st.write(f"**{len(items)}** title(s) in your watchlist.")
    if items:
        st.dataframe(wl.to_dataframe(items), width="stretch",
                     hide_index=True)

        # --- Export ---
        st.markdown("**Export**")
        e1, e2, e3 = st.columns(3)
        e1.download_button("⬇️ CSV", wl.to_csv_bytes(items),
                           file_name="watchlist.csv", mime="text/csv")
        e2.download_button("⬇️ Excel", wl.to_excel_bytes(items),
                           file_name="watchlist.xlsx",
                           mime="application/vnd.openxmlformats-officedocument."
                                "spreadsheetml.sheet")
        e3.download_button("⬇️ JSON", wl.to_json_bytes(items),
                           file_name="watchlist.json", mime="application/json")

    # --- Import ---
    st.markdown("---")
    st.markdown("**Import a watchlist** (CSV / Excel / JSON)")
    up = st.file_uploader("Upload a file", type=["csv", "xlsx", "xls", "json"],
                          label_visibility="collapsed")
    if up is not None and st.button("📥 Import file"):
        imported, msg = wl.from_upload(up)
        if imported is not None:
            # Merge, skipping titles already present.
            merged = list(st.session_state.watchlist)
            existing = {i["title"].lower() for i in merged}
            added = 0
            for it in imported:
                if it["title"] and it["title"].lower() not in existing:
                    merged.append(it)
                    existing.add(it["title"].lower())
                    added += 1
            st.session_state.watchlist = merged
            st.success(f"{msg[1]} Added {added} new item(s).")
        else:
            getattr(st, msg[0])(msg[1])

# --------------------------------------------------------------------- #
# Tab 4: Seaborn (classic static charts)
# --------------------------------------------------------------------- #
with tab_seaborn:
    st.subheader("Classic charts — Matplotlib & Seaborn")
    st.caption("Static charts rendered with Seaborn, shown for the current "
               "filter selection.")
    st.pyplot(charts.sns_genre_countplot(fdf))
    st.pyplot(charts.sns_rating_box(fdf))
