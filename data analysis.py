import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px
import plotly.figure_factory as ff

# -------------------------------
# 1. Load Data
# -------------------------------
@st.cache_data
def load_data():
    conn = sqlite3.connect("imdb_2024_movies_new.db")
    df = pd.read_sql("SELECT * FROM movies", conn)
    conn.close()

    # Clean numeric columns
    df["Rating"] = pd.to_numeric(df["Rating"], errors="coerce")
    df["Votes"] = (
        df["Votes"].astype(str)
        .str.replace("K", "000")
        .str.replace("M", "000000")
        .str.replace(",", "")
    )
    df["Votes"] = pd.to_numeric(df["Votes"], errors="coerce")

    # Extract main genre (first one if multiple)
    df["Main_Genre"] = df["Genre"].astype(str).str.split(",").str[0]

    # Convert Duration to minutes
    def duration_to_min(x):
        if pd.isna(x):
            return None
        if "h" in x and "m" in x:
            h, m = x.split("h")
            return int(h.strip()) * 60 + int(m.strip().replace("m", ""))
        elif "h" in x:
            return int(x.replace("h", "").strip()) * 60
        elif "m" in x:
            return int(x.replace("m", "").strip())
        return None

    df["Duration_Min"] = df["Duration"].apply(duration_to_min)

    return df.dropna(subset=["Rating", "Votes"])

df = load_data()

st.title("🎬 IMDb 2024 Movies Dashboard")

# -------------------------------
# 2. Top 10 by Rating
# -------------------------------
st.subheader("⭐ Top 10 Movies by Rating")
top_rating = df.sort_values("Rating", ascending=False).head(10)
fig_rating = px.bar(
    top_rating, x="Title", y="Rating", text="Rating",
    color="Rating", color_continuous_scale="viridis"
)
st.plotly_chart(fig_rating, use_container_width=True)

# -------------------------------
# 3. Top 10 by Votes
# -------------------------------
st.subheader("🔥 Top 10 Movies by Votes")
top_votes = df.sort_values("Votes", ascending=False).head(10)
fig_votes = px.bar(
    top_votes, x="Title", y="Votes", text="Votes",
    color="Votes", color_continuous_scale="plasma"
)
st.plotly_chart(fig_votes, use_container_width=True)

# -------------------------------
# 4. Genre Distribution
# -------------------------------
st.subheader("🎭 Genre Distribution")
genre_counts = df["Main_Genre"].value_counts().reset_index()
genre_counts.columns = ["Genre", "Count"]
fig_genre = px.bar(genre_counts, x="Genre", y="Count", title="Movies per Genre")
st.plotly_chart(fig_genre, use_container_width=True)

# -------------------------------
# 5. Average Duration by Genre
# -------------------------------
st.subheader("⏳ Average Duration by Genre")
avg_duration = df.groupby("Main_Genre")["Duration_Min"].mean().reset_index()
fig_duration = px.bar(
    avg_duration, x="Duration_Min", y="Main_Genre",
    orientation="h", title="Average Duration (minutes)"
)
st.plotly_chart(fig_duration, use_container_width=True)

# -------------------------------
# 6. Voting Trends by Genre
# -------------------------------
st.subheader("📊 Average Votes by Genre")
avg_votes = df.groupby("Main_Genre")["Votes"].mean().reset_index()
fig_votes_genre = px.bar(
    avg_votes, x="Main_Genre", y="Votes", title="Average Votes per Genre"
)
st.plotly_chart(fig_votes_genre, use_container_width=True)

# -------------------------------
# 7. Rating Distribution
# -------------------------------
st.subheader("⭐ Rating Distribution")
fig_hist = px.histogram(df, x="Rating", nbins=20, title="Histogram of Ratings")
st.plotly_chart(fig_hist, use_container_width=True)

# -------------------------------
# 8. Genre-Based Rating Leaders
# -------------------------------
st.subheader("🏆 Top Rated Movie per Genre")
leaders = df.loc[df.groupby("Main_Genre")["Rating"].idxmax()][["Main_Genre", "Title", "Rating"]]
st.dataframe(leaders)

# -------------------------------
# 9. Most Popular Genres by Voting
# -------------------------------
st.subheader("📈 Genres with Highest Total Votes")
genre_votes = df.groupby("Main_Genre")["Votes"].sum().reset_index()
fig_pie = px.pie(genre_votes, names="Main_Genre", values="Votes", title="Votes by Genre")
st.plotly_chart(fig_pie, use_container_width=True)

# -------------------------------
# 10. Duration Extremes
# -------------------------------
st.subheader("⏱️ Shortest & Longest Movies")
shortest = df.loc[df["Duration_Min"].idxmin()][["Title", "Duration_Min"]]
longest = df.loc[df["Duration_Min"].idxmax()][["Title", "Duration_Min"]]
st.write("**Shortest Movie:**", shortest["Title"], "-", shortest["Duration_Min"], "min")
st.write("**Longest Movie:**", longest["Title"], "-", longest["Duration_Min"], "min")

# -------------------------------
# 11. Ratings by Genre (Heatmap)
# -------------------------------
st.subheader("🌡️ Ratings by Genre Heatmap")
heatmap_data = df.pivot_table(index="Main_Genre", values="Rating", aggfunc="mean").reset_index()
fig_heatmap = px.imshow(
    heatmap_data.set_index("Main_Genre").T,
    text_auto=True, aspect="auto", title="Average Ratings by Genre"
)
st.plotly_chart(fig_heatmap, use_container_width=True)

# -------------------------------
# 12. Correlation Analysis
# -------------------------------
st.subheader("📉 Correlation: Rating vs Votes")
fig_scatter = px.scatter(
    df, x="Votes", y="Rating", hover_data=["Title"],
    trendline="ols", title="Correlation between Ratings & Votes"
)
st.plotly_chart(fig_scatter, use_container_width=True)
