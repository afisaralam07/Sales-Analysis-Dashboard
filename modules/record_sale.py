import streamlit as st
from db.db_config import get_connection
import datetime

def record_sale():
    # === Gradient Dashboard CSS, Input boxes white and crisp ===
    st.markdown("""
<style>
[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #101426 0%, #23304a 100%) !important;
    min-height: 100vh !important;
    color: #d4d8e3 !important;
}
div.block-container, table, th, td, label, p, span, li {
    color: #d4d8e3 !important;
}
h1, h2, h3, h4, h5, h6 {
    color: #e6e8f0 !important;
    font-weight: 700;
}
section[data-testid="stSidebar"] {
    background: #141b2d !important;
    color: #cfd3e0 !important;
}
/* Input fields and dropdowns match Add Product style! */
input[type="text"], input[type="number"], textarea {
    background: #fff !important;
    color: #101426 !important;
    border: 1px solid #3d4670 !important;
    border-radius: 10px !important;
    font-size: 1.07rem !important;
    font-weight: 600 !important;
}
.stSelectbox > div > div,
.stSelectbox [data-baseweb="select"],
.stSelectbox [data-baseweb="menu"],
.stSelectbox [data-baseweb="option"] {
    background-color: #fff !important;
    color: #101426 !important;
    border-radius: 10px !important;
    font-size: 1.07rem !important;
    font-weight: 600 !important;
}
label {
    color: #bfc7da !important;
    font-weight: 500 !important;
}
.stButton > button {
    background: linear-gradient(100deg, #467efb 0%, #5effd2 90%) !important;
    color: #101426 !important;
    font-weight: 700;
    border-radius: 25px;
    padding: 10px 25px;
    border: none;
    font-size: 1.07rem;
    margin-top: 10px;
    margin-bottom: 10px;
    transition: 0.3s;
}
.stButton > button:hover {
    background: linear-gradient(100deg, #1d234d 0%, #2ff5c6 90%) !important;
    color: white !important;
    cursor: pointer;
}
</style>
    """, unsafe_allow_html=True)

    st.title("Record New Sale")

    # === Fetch product list once from DB ===
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, product_name FROM products")
    products = cursor.fetchall()
    cursor.close()

    if not products:
        st.warning("No products available. Please add a product first.")
        return

    # === Form fields ===
    customer_name = st.text_input("Customer Name")
    product_dict = {f"{name} (ID: {pid})": pid for pid, name in products}
    selected_product = st.selectbox("Select Product", list(product_dict.keys()))
    quantity = st.number_input("Quantity", min_value=1, step=1)
    discount = st.number_input("Discount (%)", min_value=0.0, max_value=100.0, step=0.5)
    order_date = st.date_input("Order Date", value=datetime.date.today())
    region = st.selectbox("Region", ["North", "South", "East", "West"])
    city = st.text_input("City")
    channel = st.selectbox("Sales Channel", ["Online"])
    status = st.selectbox("Order Status", ["Completed", "Pending", "Cancelled"])

    # === Record Sale Button ===
    if st.button("Record Sale"):
        if customer_name and city:
            product_id = product_dict[selected_product]
            cursor = conn.cursor()
            query = """
                INSERT INTO sales
                (order_date, customer_name, product_id, quantity, discount, region, city, channel, order_status)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            values = (order_date, customer_name, product_id, quantity, discount, region, city, channel, status)
            cursor.execute(query, values)
            conn.commit()
            cursor.close()
            conn.close()
            st.success(f"Sale recorded successfully for '{customer_name}'!")
        else:
            st.warning("Please fill all fields correctly.")

