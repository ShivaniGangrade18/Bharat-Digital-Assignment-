import streamlit as st
import pandas as pd
import requests
import matplotlib.pyplot as plt

# -------------------------------
# CONFIGURATION
# -------------------------------
AGRI_API = "https://api.data.gov.in/resource/9ef84268-d588-465a-a308-a864a43d0070"  # Crop production API
RAINFALL_API = "https://api.data.gov.in/resource/bc4b8391-e25b-47da-9dd2-bd48e6ac4161"  # Rainfall API
API_KEY = "579b464db66ec23bdd0000011aa2ef3409254c1e5a1e000d599d0c03"

# -------------------------------
# DATA FETCH FUNCTIONS
# -------------------------------
@st.cache_data(show_spinner=False)
def fetch_crop_data(limit=1000):
    """Fetch agriculture crop production data"""
    params = {
        "api-key": API_KEY,
        "format": "json",
        "limit": limit
    }
    try:
        r = requests.get(AGRI_API, params=params)
        data = r.json().get("records", [])
        df = pd.DataFrame(data)

        if not df.empty:
            # ✅ Rename columns according to the actual API fields
            df.rename(columns={
                "State Name": "state",
                "District Name": "district",
                "Crop Year": "year",
                "Season": "season",
                "Crop": "crop",
                "Area": "area",
                "Production": "production"
            }, inplace=True)

            # ✅ Clean numeric fields
            df["production"] = pd.to_numeric(df["production"], errors="coerce")
            df["area"] = pd.to_numeric(df["area"], errors="coerce")
            df["year"] = pd.to_numeric(df["year"], errors="coerce")

            # Remove invalid rows
            df.dropna(subset=["production", "year"], inplace=True)
        return df

    except Exception as e:
        st.error(f"Error fetching crop data: {e}")
        return pd.DataFrame()


@st.cache_data(show_spinner=False)
def fetch_rainfall_data(limit=1000):
    """Fetch rainfall data"""
    params = {
        "api-key": API_KEY,
        "format": "json",
        "limit": limit
    }
    try:
        r = requests.get(RAINFALL_API, params=params)
        data = r.json().get("records", [])
        df = pd.DataFrame(data)

        if not df.empty:
            df.rename(columns={
                "SUBDIVISION": "state",
                "YEAR": "year",
                "ANNUAL_RAINFALL": "rainfall"
            }, inplace=True)
            df["rainfall"] = pd.to_numeric(df["rainfall"], errors="coerce")
            df["year"] = pd.to_numeric(df["year"], errors="coerce")
            df.dropna(subset=["rainfall", "year"], inplace=True)
        return df

    except Exception as e:
        st.error(f"Error fetching rainfall data: {e}")
        return pd.DataFrame()

# -------------------------------
# ANALYTICAL FUNCTIONS
# -------------------------------
def compare_rainfall(state1, state2, years):
    rain = fetch_rainfall_data()
    if rain.empty:
        return pd.Series(dtype=float)

    recent_years = rain["year"].sort_values(ascending=False).unique()[:years]
    df = rain[rain["year"].isin(recent_years) & rain["state"].isin([state1, state2])]
    result = df.groupby("state")["rainfall"].mean()
    return result


def top_crops_by_state(state, year, top_n=3):
    crops = fetch_crop_data()
    if crops.empty:
        return pd.Series(dtype=float)

    df = crops[(crops["state"].str.lower() == state.lower()) & (crops["year"] == year)]
    result = df.groupby("crop")["production"].sum().sort_values(ascending=False).head(top_n)
    return result

# -------------------------------
# FRONTEND (Streamlit UI)
# -------------------------------
st.set_page_config(page_title="AI Agriculture Q&A 🇮🇳", page_icon="🌾", layout="centered")

st.title("🌾 AI-Powered Agriculture & Climate Q&A System (data.gov.in)")
st.caption("Answers generated live using official open government datasets")

st.markdown("### Ask your question 👇")

option = st.selectbox(
    "Select question type:",
    [
        "Compare rainfall between two states",
        "Top produced crops in a state (for a year)"
    ]
)

if option == "Compare rainfall between two states":
    s1 = st.text_input("Enter first state name (e.g., Madhya Pradesh)")
    s2 = st.text_input("Enter second state name (e.g., Maharashtra)")
    n = st.number_input("Enter number of recent years to compare", min_value=1, max_value=10, value=5)

    if st.button("Compare Rainfall"):
        if s1 and s2:
            res = compare_rainfall(s1, s2, n)
            if not res.empty:
                st.subheader("Average Annual Rainfall (mm)")
                st.bar_chart(res)
                st.write(res)
                st.info(
                    f"📚 Source: IMD Annual Rainfall Data (data.gov.in)\n"
                    f"Years considered: last {n} available years"
                )
            else:
                st.warning("No rainfall data found for given states.")

elif option == "Top produced crops in a state (for a year)":
    state = st.text_input("Enter state name (e.g., Gujarat)")
    year = st.number_input("Enter crop year (e.g., 2020)", min_value=1997, max_value=2025, value=2000)
    m = st.number_input("Enter number of top crops to show", min_value=1, max_value=10, value=3)

    if st.button("Show Top Crops"):
        if state:
            res = top_crops_by_state(state, year, m)
            if not res.empty:
                st.subheader(f"Top {m} crops in {state} ({year})")
                fig, ax = plt.subplots()
                res.plot(kind="bar", ax=ax, color="skyblue")
                st.pyplot(fig)
                st.write(res)
                st.info(
                    f"📚 Source: Ministry of Agriculture – Crop Production Data (data.gov.in)"
                )
            else:
                st.warning("No crop data found for given state/year.")

st.markdown("---")
st.markdown("👩‍💻 *Built by Shivani Gangrade — integrates data.gov.in APIs for Agriculture & IMD Climate Data*")
