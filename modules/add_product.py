import streamlit as st
from db.db_config import get_connection

def add_product():
    st.markdown("""
    <style>
[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #101426 0%, #23304a 100%) !important;
    min-height: 100vh !important;
    color: #d4d8e3 !important;  /*  Darker text instead of pure white */
}

/* All text in blocks */
div.block-container, table, th, td, label, p, span, li {
    color: #d4d8e3 !important; /* Medium-light grey for good readability */
}

/* Headers */
h1, h2, h3, h4, h5, h6 {
    color: #e6e8f0 !important; /* Slightly brighter than body text */
    font-weight: 700;
}

/* Sidebar text */
section[data-testid="stSidebar"] {
    background: #141b2d !important;
    color: #cfd3e0 !important;
}

/* Buttons remain same as before */
.stButton > button {
    background: linear-gradient(100deg, #467efb 0%, #5effd2 90%) !important;
    color: #101426 !important;
    font-weight: 700;
    border-radius: 25px;
    padding: 10px 25px;
    border: none;
    transition: 0.3s ease;
}
.stButton > button:hover {
    background: linear-gradient(100deg, #1d234d 0%, #2ff5c6 90%) !important;
    color: white !important;
    cursor: pointer;
}
</style>

    """, unsafe_allow_html=True)

    st.title("Add New Product")

    # Input fields
    product_name = st.text_input("Product Name")
    category = st.selectbox("Category", ["Electronics", "Clothing", "Footwear", "Home & Living", "Beauty & Personal Care"])
    unit_price = st.number_input("Unit Price (₹)", min_value=1.0, format="%.2f")
    stock = st.number_input("Stock Quantity", min_value=0, step=1)

    if st.button("Add Product"):
        if product_name and category and unit_price and stock >= 0:
            conn = get_connection()
            cursor = conn.cursor()

            query = "INSERT INTO products (product_name, category, unit_price, stock) VALUES (%s, %s, %s, %s)"
            values = (product_name, category, unit_price, stock)
            cursor.execute(query, values)
            conn.commit()

            cursor.close()
            conn.close()

            st.success(f"Product '{product_name}' added successfully!")
        else:
            st.warning("Please fill all fields correctly.")
