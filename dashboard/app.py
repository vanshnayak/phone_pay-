import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(layout="wide")

# ================= LOAD DATA =================
@st.cache_data
def load_data():
    base_path = os.path.dirname(os.path.dirname(__file__))
    file_path = os.path.join(base_path, "data", "processed", "transactions.csv")
    return pd.read_csv(file_path)

df = load_data()

# ================= SIDEBAR =================
st.sidebar.title("📱 PhonePe Dashboard")

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Charts", "Map Insights", "Top Performers"]
)

# ================= FILTERS =================
st.sidebar.subheader("🔍 Filters")

state = st.sidebar.selectbox("State", ["All"] + sorted(df["state"].unique()))
year = st.sidebar.selectbox("Year", ["All"] + sorted(df["year"].unique()))
txn_type = st.sidebar.selectbox("Transaction Type", ["All"] + sorted(df["type"].unique()))

# Apply filters
filtered_df = df.copy()

if state != "All":
    filtered_df = filtered_df[filtered_df["state"] == state]

if year != "All":
    filtered_df = filtered_df[filtered_df["year"] == year]

if txn_type != "All":
    filtered_df = filtered_df[filtered_df["type"] == txn_type]

# ================= DASHBOARD =================
if page == "Dashboard":
    st.title("📊 PhonePe Transaction Dashboard")
    
    col1, col2, col3 = st.columns(3)

    col1.metric("💰 Total Amount", f"{filtered_df['amount'].sum():,.0f}")
    col2.metric("📈 Total Transactions", f"{filtered_df['count'].sum():,.0f}")
    col3.metric("📊 Avg Transaction", f"{filtered_df['amount'].mean():,.0f}")

    st.markdown("---")

    st.subheader("📋 Transaction Details")
    st.dataframe(filtered_df.head(100))


# ================= CHARTS =================
elif page == "Charts":
    st.title("📊 Charts & Analytics")

    st.subheader("📅 Year-wise Transactions")
    yearly = filtered_df.groupby("year")["amount"].sum().reset_index()
    fig1 = px.bar(yearly, x="year", y="amount", color="year")
    st.plotly_chart(fig1, use_container_width=True)

    st.subheader("💳 Transaction Type Distribution")
    pie = filtered_df.groupby("type")["amount"].sum().reset_index()
    fig2 = px.pie(pie, names="type", values="amount")
    st.plotly_chart(fig2, use_container_width=True)

    st.subheader("🏆 Top States")
    top_states = (
        filtered_df.groupby("state")["amount"]
        .sum()
        .reset_index()
        .sort_values(by="amount", ascending=False)
        .head(10)
    )
    fig3 = px.bar(top_states, x="state", y="amount", color="state")
    st.plotly_chart(fig3, use_container_width=True)


# ================= MAP INSIGHTS (FINAL FIXED) =================
elif page == "Map Insights":
    st.title("🗺️ Animated India Map Insights")

    # Prepare data
    map_data = df.groupby(["state", "year"])["amount"].sum().reset_index()

    # 🔥 Convert state → ISO codes (India standard)
    state_mapping = {
        "andhra-pradesh": "IN-AP",
        "arunachal-pradesh": "IN-AR",
        "assam": "IN-AS",
        "bihar": "IN-BR",
        "chhattisgarh": "IN-CT",
        "goa": "IN-GA",
        "gujarat": "IN-GJ",
        "haryana": "IN-HR",
        "himachal-pradesh": "IN-HP",
        "jharkhand": "IN-JH",
        "karnataka": "IN-KA",
        "kerala": "IN-KL",
        "madhya-pradesh": "IN-MP",
        "maharashtra": "IN-MH",
        "manipur": "IN-MN",
        "meghalaya": "IN-ML",
        "mizoram": "IN-MZ",
        "nagaland": "IN-NL",
        "odisha": "IN-OR",
        "punjab": "IN-PB",
        "rajasthan": "IN-RJ",
        "sikkim": "IN-SK",
        "tamil-nadu": "IN-TN",
        "telangana": "IN-TG",
        "tripura": "IN-TR",
        "uttar-pradesh": "IN-UP",
        "uttarakhand": "IN-UT",
        "west-bengal": "IN-WB",
        "delhi": "IN-DL"
    }

    map_data["code"] = map_data["state"].map(state_mapping)

    # Remove nulls
    map_data = map_data.dropna()

    # Convert year to string
    map_data["year"] = map_data["year"].astype(str)

    # 🔥 FINAL MAP
    fig = px.choropleth(
        map_data,
        locations="code",
        locationmode="ISO-3",  # required for country map
        color="amount",
        hover_name="state",
        animation_frame="year",
        color_continuous_scale="Viridis",
        title="Year-wise Transaction Growth (India)"
    )

    st.plotly_chart(fig, use_container_width=True)


# ================= TOP PERFORMERS =================
elif page == "Top Performers":
    st.title("🏆 Top Performers")

    top_states = (
        filtered_df.groupby("state")["amount"]
        .sum()
        .reset_index()
        .sort_values(by="amount", ascending=False)
        .head(10)
    )

    st.subheader("Top States")
    st.dataframe(top_states)