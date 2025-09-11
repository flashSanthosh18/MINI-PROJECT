import streamlit as st
import pandas as pd

# -------------------------------
# Load Data
# -------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("imdb_2024_movies_new.csv")
    df["Rating"] = pd.to_numeric(df["Rating"], errors="coerce")
    df["Votes"] = (
        df["Votes"]
        .astype(str)
        .str.replace("K", "000")
        .str.replace("M", "000000")
        .str.replace(",", "")
    )
    df["Votes"] = pd.to_numeric(df["Votes"], errors="coerce")
    
    # Convert Duration to minutes
    def duration_to_min(x):
        try:
            parts = str(x).split(" ")
            hrs = int(parts[0].replace("h", "")) if "h" in parts[0] else 0
            mins = int(parts[1].replace("m", "")) if len(parts) > 1 else 0
            return hrs * 60 + mins
        except:
            return None

    df["Duration_Min"] = df["Duration"].apply(duration_to_min)
    return df.dropna(subset=["Rating", "Votes", "Duration_Min"])

df = load_data()

st.title("🎬 IMDb 2024 Movies Dashboard")
st.subheader("🔎 Interactive Movie Filtering")

# -------------------------------
# Filtering Controls
# -------------------------------
st.sidebar.header("📌 Filters")

# 1. Duration Filter
duration_filter = st.sidebar.radio(
    "Select Duration Range:",
    ("All", "< 2 hrs", "2–3 hrs", "> 3 hrs")
)

# 2. Rating Filter
rating_filter = st.sidebar.slider("Minimum Rating:", 0.0, 10.0, 0.0, 0.1)

# 3. Votes Filter
votes_filter = st.sidebar.number_input("Minimum Votes:", min_value=0, step=1000, value=0)

# 4. Genre Filter
genres = df["Genre"].dropna().unique()
genre_filter = st.sidebar.multiselect("Select Genres:", genres)

# -------------------------------
# Apply Filters
# -------------------------------
filtered_df = df.copy()

# Apply Duration Filter
if duration_filter == "< 2 hrs":
    filtered_df = filtered_df[filtered_df["Duration_Min"] < 120]
elif duration_filter == "2–3 hrs":
    filtered_df = filtered_df[(filtered_df["Duration_Min"] >= 120) & (filtered_df["Duration_Min"] <= 180)]
elif duration_filter == "> 3 hrs":
    filtered_df = filtered_df[filtered_df["Duration_Min"] > 180]

# Apply Rating Filter
filtered_df = filtered_df[filtered_df["Rating"] >= rating_filter]

# Apply Votes Filter
filtered_df = filtered_df[filtered_df["Votes"] >= votes_filter]

# Apply Genre Filter
if genre_filter:
    filtered_df = filtered_df[filtered_df["Genre"].isin(genre_filter)]

# -------------------------------
# Display Results
# -------------------------------
st.write(f"### 🎯 Filtered Results: {len(filtered_df)} Movies Found")
st.dataframe(filtered_df[["Title", "Genre", "Rating", "Votes", "Duration"]])
