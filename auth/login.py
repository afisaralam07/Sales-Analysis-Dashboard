import streamlit as st
from db.db_config import get_connection

def login():
    st.set_page_config(page_title="Login / Signup", layout="centered")

    # Session states
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False
    if "show_signup" not in st.session_state:
        st.session_state.show_signup = False

    # CSS
    st.markdown("""
<style>
[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #101426 0%, #23304a 100%) !important;
    min-height: 100vh;
    color: white;
    display: flex;
    justify-content: center;
    align-items: center;
}

/* Centered login box with shadow and rounded corners */
.login-box {
    background: rgba(30,36,69,0.98);
    padding: 40px 32px;
    max-width: 410px;
    margin: 40px auto;
    border-radius: 18px;
    box-shadow: 0 8px 32px rgba(0,0,0,0.22);
    text-align: center;
    position: relative;
}

.login-box h2 {
    color: #e6e8f0;
    font-size: 2.2rem;
    font-weight: 700;
    margin-bottom: 30px;
    margin-top: 0;
    letter-spacing: 0.7px;
}

/* Input fields uniform, no resize on focus */
.stTextInput > div > div > input {
    background: #f6f8fc !important;
    color: #23284e !important;
    border-radius: 9px;
    font-size: 1.06rem !important;
    padding: 13px !important;
    border: 1.3px solid #3d4670;
    width: 100% !important;
    min-height: 44px !important;
    max-height: 44px !important;
    box-sizing: border-box !important;
    transition: none !important;
}
.stTextInput > div > div > input:focus {
    border: 1.3px solid #467efb !important;
    box-shadow: 0 0 5px #467efb55 !important;
    min-height: 44px !important;
    max-height: 44px !important;
    padding: 13px !important;
    font-size: 1.06rem !important;
    box-sizing: border-box !important;
}

/* Placeholder color */
.stTextInput > div > div > input::placeholder {
    color: #8a90ad !important;
}

/* Label styling */
label {
    color: #bfc7da !important;
    font-weight: 500 !important;
    margin-bottom: 7px !important;
    text-align: left;
}

.stButton > button {
    width: 100% !important;
    background: linear-gradient(90deg, #48c6ef 0%, #6fedd6 100%) !important;
    color: #101426 !important;
    font-weight: bold !important;
    border-radius: 25px !important;
    font-size: 1.07rem !important;
    padding: 12px;
    margin-top: 16px;
    margin-bottom: 0;
    border: none !important;
}
.stButton > button:hover {
    background: linear-gradient(90deg, #232d48 0%, #2ff5c6 100%) !important;
    color: #fff !important;
}

/* Footer/Link styling */
.link {
    margin-top: 18px;
    font-size: 1rem;
}

.link a {
    color: #5effd2;
    text-decoration: underline;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)


    st.markdown('<div class="form-container">', unsafe_allow_html=True)

    # SIGNUP FORM
    if st.session_state.show_signup:
        st.markdown('<div class="form-title">Create Account</div>', unsafe_allow_html=True)
        email = st.text_input("Email", key="signup_email")
        password = st.text_input("Password", type="password", key="signup_pass")

        if st.button("Sign Up"):
            if email and password:
                conn = get_connection()
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM users WHERE username = %s", (email,))
                if cursor.fetchone():
                    st.error("User already exists.")
                else:
                    cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (email, password))
                    conn.commit()
                    st.success("Account created! Please log in.")
                    st.session_state.show_signup = False
                conn.close()
            else:
                st.warning("Please fill in both fields.")

        if st.button("Back to Login"):
            st.session_state.show_signup = False

    # LOGIN FORM
    else:
        st.markdown('<div class="form-title">Welcome Back</div>', unsafe_allow_html=True)
        username = st.text_input("Email", key="login_email")
        password = st.text_input("Password", type="password", key="login_pass")

        if st.button("Login"):
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM users WHERE username=%s AND password=%s", (username, password))
            user = cursor.fetchone()
            conn.close()

            if user:
                st.session_state.logged_in = True
                st.session_state.username = username
                st.success("Login successful!")
                st.rerun()
            else:
                st.error("Invalid email or password.")

        if st.button("Don't have an account? Sign Up"):
            st.session_state.show_signup = True

    st.markdown('</div>', unsafe_allow_html=True)
