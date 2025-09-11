import streamlit as st
import pandas as pd
import plotly.express as px
import os

# -------------------------------
# 1. Load Data
# -------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("imdb_2024_movies.csv")  # ensure CSV is in same folder
    df.rename(columns={
        "Movie Name": "Title",
        "Ratings": "Rating",
        "Voting Counts": "Votes",
        "Duration": "Duration"
    }, inplace=True)

    df["Rating"] = pd.to_numeric(df["Rating"], errors="coerce")
    df["Votes"] = pd.to_numeric(
        df["Votes"].astype(str).str.replace("K", "000").str.replace("M", "000000").str.replace(",", ""),
        errors="coerce"
    )

    # Convert duration to minutes
    def to_minutes(x):
        try:
            if "h" in x and "m" in x:
                h, m = x.split("h")
                return int(h.strip()) * 60 + int(m.strip("m "))
            elif "h" in x:
                return int(x.strip("h ")) * 60
            elif "m" in x:
                return int(x.strip("m "))
        except:
            return None
    df["Duration_Min"] = df["Duration"].astype(str).apply(to_minutes)

    return df.dropna(subset=["Rating", "Votes", "Duration_Min"])

df = load_data()

st.title("🎬 IMDb 2024 Movies Dashboard")

# -------------------------------
# 2. Interactive Filters
# -------------------------------
st.sidebar.header("🔍 Filters")

# Duration filter
duration_filter = st.sidebar.radio(
    "Duration (Hours)", 
    ("All", "< 2 hrs", "2–3 hrs", "> 3 hrs")
)

# Rating filter
rating_min = st.sidebar.slider("Minimum Rating", 0.0, 10.0, 0.0, 0.1)

# Votes filter
votes_min = st.sidebar.number_input("Minimum Votes", min_value=0, value=0, step=1000)

# Genre filter
genres = st.sidebar.multiselect("Select Genres", sorted(df["Genre"].unique()))

# Apply filters
filtered = df.copy()
if duration_filter == "< 2 hrs":
    filtered = filtered[filtered["Duration_Min"] < 120]
elif duration_filter == "2–3 hrs":
    filtered = filtered[(filtered["Duration_Min"] >= 120) & (filtered["Duration_Min"] <= 180)]
elif duration_filter == "> 3 hrs":
    filtered = filtered[filtered["Duration_Min"] > 180]

filtered = filtered[filtered["Rating"] >= rating_min]
filtered = filtered[filtered["Votes"] >= votes_min]
if genres:
    filtered = filtered[filtered["Genre"].isin(genres)]

st.subheader("🎯 Filtered Results")
st.dataframe(filtered[["Title", "Genre", "Rating", "Votes", "Duration"]])

# -------------------------------
# 3. Visualization Example
# -------------------------------
st.subheader("⭐ Top 10 Movies by Rating (Filtered Data)")
top10 = filtered.sort_values("Rating", ascending=False).head(10)
fig = px.bar(top10, x="Title", y="Rating", color="Rating", text="Rating", color_continuous_scale="viridis")
st.plotly_chart(fig, use_container_width=True)

# -------------------------------
# 4. Auto-launch Streamlit
# -------------------------------
if __name__ == "__main__":
    script_path = os.path.abspath(__file__)
    os.system(f'streamlit run "{script_path}"')
