import streamlit as st
import pandas as pd
import plotly.express as px

# -------------------------------
# 1. Load Data
# -------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("imdb_2024_movies.csv")  # make sure file exists
    df["Rating"] = pd.to_numeric(df["Rating"], errors="coerce")
    df["Votes"] = (
        df["Votes"].astype(str)
        .str.replace("K", "000")
        .str.replace("M", "000000")
        .str.replace(",", "")
    )
    df["Votes"] = pd.to_numeric(df["Votes"], errors="coerce")
    return df.dropna(subset=["Rating", "Votes"])

df = load_data()

st.title("🎬 IMDb 2024 Movies Dashboard")
st.subheader("⭐ Top 10 Movies by Rating and Voting Counts")

# -------------------------------
# 2. Top 10 by Rating
# -------------------------------
top_rating = df.sort_values("Rating", ascending=False).head(10)
fig_rating = px.bar(
    top_rating,
    x="Title",
    y="Rating",
    title="Top 10 Movies by Rating",
    text="Rating",
    color="Rating",
    color_continuous_scale="viridis"
)
st.plotly_chart(fig_rating, use_container_width=True)

# -------------------------------
# 3. Top 10 by Votes
# -------------------------------
top_votes = df.sort_values("Votes", ascending=False).head(10)
fig_votes = px.bar(
    top_votes,
    x="Title",
    y="Votes",
    title="Top 10 Movies by Votes",
    text="Votes",
    color="Votes",
    color_continuous_scale="plasma"
)
st.plotly_chart(fig_votes, use_container_width=True)

# -------------------------------
# AUTO-LAUNCH STREAMLIT
# -------------------------------
if __name__ == "__main__":
    import os, sys
    script_path = os.path.abspath(__file__)
    os.system(f'streamlit run "{script_path}"')
