import streamlit as st
import pandas as pd
import plotly.express as px
from db.db_config import get_connection
from datetime import datetime
from utils.pdf_invoice import generate_invoice
from openai import OpenAI 
import os

client = OpenAI()  

def dashboard():
    st.set_page_config(page_title="Sales Dashboard", layout="wide")

    st.markdown("""
<style>
[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #101426 0%, #23304a 100%) !important;
    min-height: 100vh !important;
    color: #d4d8e3 !important;
    transition: background 0.1s;
}

section[data-testid="stSidebar"] {
    background: linear-gradient(135deg, #101426 0%, #1a2037 100%) !important;
}

}
section[data-testid="stSidebar"] div {
    background: transparent !important;
}
section[data-testid="stSidebar"] div {
    background: transparent !important;
}

    
    /* SIDEBAR MULTISELECT CHIPS TRANSPARENT */
    [data-testid="stSidebar"] .stMultiSelect, 
    [data-testid="stSidebar"] .stMultiSelect > div, 
    [data-testid="stSidebar"] .stMultiSelect [data-baseweb="tag"], 
    [data-testid="stSidebar"] .stMultiSelect [data-baseweb="tag"] span,
    [data-testid="stSidebar"] .stMultiSelect [data-baseweb="listbox"],
    [data-testid="stSidebar"] .stMultiSelect [data-baseweb="select"] {
        background: transparent !important;
        background-color: transparent !important;
        color: #e2e8f0 !important;
        border: none !important;
        box-shadow: none !important;
    }
    [data-testid="stSidebar"] .stMultiSelect [data-baseweb="tag"] {
        border: 1px solid #314572 !important;
        border-radius: 10px !important;
        font-size: 0.95em !important;
        background: rgba(49, 69, 114, 0.3) !important;
    }
    [data-testid="stSidebar"] .stMultiSelect [data-baseweb="tag"] span {
        color: #e2e8f0 !important;
        font-weight: 500 !important;
    }
    
    /* SIDEBAR INPUT FIELDS */
    [data-testid="stSidebar"] input, 
    [data-testid="stSidebar"] textarea {
        background: rgba(255,255,255,0.95) !important;
        color: #101426 !important;
        border: 1px solid #3d4670 !important;
        border-radius: 10px !important;
        font-size: 1.07rem !important;
        font-weight: 600 !important;
    }
    [data-testid="stSidebar"] input::placeholder, 
    [data-testid="stSidebar"] textarea::placeholder {
        color: #8a90ad !important;
    }
    
    /* SIDEBAR LABELS */
    [data-testid="stSidebar"] label {
        color: #e2e8f0 !important;
        font-weight: 600 !important;
    }
    
    /* MAIN CONTENT TABLES */
    .stDataFrame, .stTable, table, th, td, 
    .stDataFrame div, .stTable div {
        background: transparent !important; 
        background-color: transparent !important;
        color: #d4d8e3 !important;
        border: none !important;
        box-shadow: none !important;
    }
    .stDataFrame *, .stTable * {
        background: transparent !important;
        color: #d4d8e3 !important;
    }
    
    /* METRICS */
    [data-testid="stMetricValue"] { 
        color: #e6e8f0 !important; 
        font-weight: 700 !important; 
        font-size: 1.7rem !important; 
    }
    [data-testid="stMetricLabel"] { 
        color: #b0b7c3 !important; 
        font-weight: 500 !important; 
        font-size: 1.1rem !important; 
    }
    [data-testid="stMetric"] { 
        background: transparent !important; 
    }
    
    /* HEADERS */
    h1, h2, h3, h4, h5, h6 { 
        color: #e2e8f0 !important; 
        font-weight: 700; 
    }
    
    /* CHARTS */
    .js-plotly-plot .svg-container, 
    .js-plotly-plot, 
    .plot-container, 
    .viewport { 
        background: transparent !important; 
    }
    
    /* MAIN CONTENT INPUTS */
    input, textarea { 
        background: #fff !important; 
        color: #101426 !important; 
        border: 1px solid #3d4670 !important;
        border-radius: 10px !important; 
        font-size: 1.07rem !important; 
        font-weight: 600 !important; 
    }
    input::placeholder, textarea::placeholder { 
        color: #8a90ad !important; 
    }
    label { 
        color: #bfc7da !important; 
        font-weight: 500 !important; 
    }
    
    /* BUTTONS */
    .stButton > button, .stDownloadButton > button {
        background: linear-gradient(100deg, #467efb 0%, #5effd2 90%) !important;
        color: #101426 !important; 
        font-weight: 700; 
        border-radius: 25px; 
        padding: 10px 25px; 
        border: none; 
        font-size: 1.07rem; 
    }
    .stButton > button:hover, .stDownloadButton > button:hover { 
        background: linear-gradient(100deg, #1d234d 0%, #2ff5c6 90%) !important;
        color: white !important; 
        cursor: pointer; 
    }
    </style>
    """, unsafe_allow_html=True)

    st.title("Sales Analysis Dashboard")

    # --- DATABASE ---
    conn = get_connection()
    query = """
        SELECT 
            s.id, s.order_date, s.customer_name, s.quantity, s.discount, s.region, s.city, s.channel, s.order_status,
            p.product_name, p.category, p.unit_price,
            (s.quantity * p.unit_price * (1 - s.discount / 100)) AS revenue
        FROM sales s
        JOIN products p ON s.product_id = p.id
    """
    df = pd.read_sql(query, conn)
    conn.close()

    if df.empty:
        st.warning("No sales data available.")
        return

    
    # Customer search
    search = st.text_input("Search Customer")
    if search:
     df = df[df["customer_name"].str.contains(search, case=False, na=False)]
     df["order_date"] = pd.to_datetime(df["order_date"])
    # Handle null/NaT dates
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    df["order_date"].fillna(pd.to_datetime("2000-01-01"), inplace=True)  # default date

        

    # --- SIDEBAR FILTERS ---
    st.sidebar.header("Filters")
    regions = st.sidebar.multiselect("Region", df["region"].unique(), default=df["region"].unique())
    categories = st.sidebar.multiselect("Category", df["category"].unique(), default=df["category"].unique())
    channels = st.sidebar.multiselect("Channel", df["channel"].unique(), default=df["channel"].unique())

    # ---DATE INPUTS ---
    default_start = df["order_date"].min().strftime("%Y/%m/%d")
    default_end = df["order_date"].max().strftime("%Y/%m/%d")
    start_date = st.sidebar.text_input("Start Date (YYYY/MM/DD)", value=default_start)
    end_date = st.sidebar.text_input("End Date (YYYY/MM/DD)", value=default_end)

    try:
        df = df[(df["order_date"] >= pd.to_datetime(start_date)) & (df["order_date"] <= pd.to_datetime(end_date))]
    except Exception:
        st.sidebar.warning("Enter valid dates as YYYY/MM/DD")

    df = df[df["region"].isin(regions)]
    df = df[df["category"].isin(categories)]
    df = df[df["channel"].isin(channels)]

    # --- KPIs ---
    now = datetime.now()
    this_month = df[df["order_date"].dt.month == now.month]
    last_month_num = now.month - 1 if now.month > 1 else 12
    last_month = df[df["order_date"].dt.month == last_month_num]

    st.subheader("Monthly KPIs")
    col1, col2, col3 = st.columns(3)
    col1.metric("This Month Revenue", f"₹{this_month['revenue'].sum():,.2f}")
    col2.metric("Last Month Revenue", f"₹{last_month['revenue'].sum():,.2f}")
    col3.metric("Orders This Month", f"{len(this_month)}")

    st.subheader("All-Time KPIs")
    col4, col5, col6 = st.columns(3)
    col4.metric("Total Revenue", f"₹{df['revenue'].sum():,.2f}")
    col5.metric("Total Orders", len(df))
    col6.metric("Avg Discount", f"{df['discount'].mean():.2f}%")

    # --- CHARTS ------
    st.markdown("---")

    st.subheader("Revenue by Category")
    fig1 = px.bar(df.groupby("category")["revenue"].sum().reset_index(), x="category", y="revenue", color="category")
    fig1.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig1, use_container_width=True)

    st.subheader("Revenue Over Time")
    fig2 = px.line(df.groupby("order_date")["revenue"].sum().reset_index(), x="order_date", y="revenue")
    fig2.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig2, use_container_width=True)

    st.subheader("Revenue by Region")
    fig3 = px.bar(df.groupby("region")["revenue"].sum().reset_index(), x="region", y="revenue", color="region")
    fig3.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig3, use_container_width=True)

    st.subheader("Revenue by Channel")
    fig4 = px.pie(df, names="channel", values="revenue")
    fig4.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig4, use_container_width=True)

    # --- TABLES / DATA ---
    st.subheader("Top 5 Products")
    top_prod = df.groupby("product_name")["revenue"].sum().nlargest(5).reset_index()
    st.dataframe(top_prod, use_container_width=True)

    st.subheader("Top 5 Customers")
    top_cust = df.groupby("customer_name")["revenue"].sum().nlargest(5).reset_index()
    st.dataframe(top_cust, use_container_width=True)

    # # --- AI DATA ASSISTANT SECTION ---
    # st.markdown("---")
    # st.subheader("AI Data Assistant")
    # user_question = st.text_input("Ask your sales data question (e.g. 'Top 3 products in West region')")

    # if user_question:
    #     sample_csv = df.head(150).to_csv(index=False)  # Token limit ke liye head(150) use karein
    #     with st.spinner("AI is thinking..."):
    #         try:
    #             response = client.chat.completions.create(
    #                 model="gpt-4o",
    #                 messages=[
    #                     {"role": "system", "content": "You are a helpful sales analytics assistant. Always reply with short, clear answers using the data."},
    #                     {"role": "user", "content": f"Given this CSV sales data:\n{sample_csv}\n\nQuestion: {user_question}"}
    #                 ],
    #                 max_tokens=400,
    #                 temperature=0.2
    #             )
    #             st.success(response.choices[0].message.content)
    #         except Exception as e:
    #             st.error("AI error: " + str(e))

    # --- PDF INVOICE & EXPORT ---
    st.markdown("---")
    st.subheader("Download Invoice")
    if not df.empty:
        selected_id = st.selectbox("Select Order ID", df["id"].unique())
        selected_order = df[df["id"] == selected_id].iloc[0].to_dict()
        pdf_data = generate_invoice(selected_order)
        st.download_button("Download Invoice PDF", data=pdf_data, file_name=f"Invoice_{selected_id}.pdf", mime="application/pdf")

    if st.session_state.get("username") == "admin":
        st.subheader("Export to CSV")
        csv = df.to_csv(index=False).encode("utf-8")
        st.download_button("Download CSV", data=csv, file_name="filtered_sales.csv", mime="text/csv")

dashboard()
