import time
import streamlit as st
from utils.auth import require_guest, login_user, validate_email
from utils.helpers import render_sidebar_header, apply_custom_css

# Redirect if already logged in
require_guest()

# Apply CSS styling
apply_custom_css()

# Render logo in sidebar
render_sidebar_header()

# Page main container
st.markdown("<h1 style='text-align: center; margin-bottom: 5px;'>🔑 Smart Campus Login</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #94a3b8; margin-bottom: 30px;'>Enter your credentials to access the Smart Campus portal</p>", unsafe_allow_html=True)

# Layout inside a card
col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    
    # Form Fields
    email = st.text_input("📧 Email Address", placeholder="e.g. john@example.com").strip()
    
    # Show/Hide password checkbox
    show_password = st.checkbox("👁️ Show Password")
    password_type = "text" if show_password else "password"
    password = st.text_input("🔒 Password", type=password_type, placeholder="Enter your password")
    
    col_rem, col_forgot = st.columns([1, 1])
    with col_rem:
        remember_me = st.checkbox("Remember Me", value=False)
    with col_forgot:
        # Forgot password button UI-only
        forgot_pressed = st.button("Forgot Password?", key="forgot_pass_btn", help="Click to request a password reset (UI Mock)")
        if forgot_pressed:
            st.info("ℹ️ Password reset link sent to registered email! (Simulation Mode)")

    submit_btn = st.button("Log In", key="login_submit_btn")
    
    if submit_btn:
        if not email or not password:
            st.error("⚠️ Please fill in all fields.")
        elif not validate_email(email):
            st.error("⚠️ Please enter a valid email format.")
        else:
            with st.spinner("Authenticating..."):
                success, message = login_user(email, password, remember_me)
                if success:
                    st.success(f"🎉 {message} Redirecting...")
                    st.balloons()
                    time.sleep(1.2)
                    st.rerun()
                else:
                    st.error(f"❌ {message}")
                    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Quick navigation
    st.markdown(
        "<div style='text-align: center; margin-top: 15px; color: #94a3b8;'>"
        "Don't have an account? <a href='./Register' target='_self' style='color: #3b82f6; font-weight: 600; text-decoration: none;'>Register here</a>."
        "</div>",
        unsafe_allow_html=True
    )
