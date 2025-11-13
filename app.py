import streamlit as st
from modules.add_product import add_product
from modules.record_sale import record_sale
from modules.dashboard import dashboard
from auth.login import login

# ---- Sidebar DARK THEME CSS ----
st.markdown("""
<style>
section[data-testid="stSidebar"] {
    background: #141b2d !important;
    color: #cfd3e0 !important;
}
/* Sidebar radio text and label */
[data-testid="stSidebar"] [role="radiogroup"], [data-testid="stSidebar"] [role="radio"], [data-testid="stSidebar"] label {
    color: #cfd3e0 !important;
    font-weight: 600 !important;
}
/* Sidebar button style */
[data-testid="stSidebar"] button {
    background: linear-gradient(100deg, #467efb 0%, #5effd2 90%) !important;
    color: #101426 !important;
    font-weight: 700;
    border-radius: 25px;
    border: none;
    margin-top: 12px;
    margin-bottom: 12px;
}
[data-testid="stSidebar"] button:hover {
    background: linear-gradient(100deg, #1d234d 0%, #2ff5c6 90%) !important;
    color: white !important;
}
</style>
""", unsafe_allow_html=True)

st.set_page_config(page_title="Sales Dashboard", layout="wide")

# ---- Session state for login ----
if 'logged_in' not in st.session_state:
    st.session_state['logged_in'] = False

if st.session_state['logged_in']:
    st.sidebar.title(f"Welcome, {st.session_state['username']}")
    page = st.sidebar.radio("Go to", ["Add Product", "Record Sale", "Dashboard"])
    if page == "Add Product":
        add_product()
    elif page == "Record Sale":
        record_sale()
    elif page == "Dashboard":
        dashboard()
    if st.sidebar.button("Logout"):
        st.session_state['logged_in'] = False
        st.session_state['username'] = ""
        st.experimental_rerun()
else:
    login()
