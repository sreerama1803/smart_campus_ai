import re
import time
import streamlit as st
from utils.auth import require_guest, validate_email, validate_password_strength, hash_password, redirect_to
from utils.database import find_user, create_user, add_log
from utils.helpers import render_sidebar_header, apply_custom_css

# Redirect if already logged in
require_guest()

# Apply CSS styling
apply_custom_css()

# Render logo in sidebar
render_sidebar_header()

# Page main headers
st.markdown("<h1 style='text-align: center; margin-bottom: 5px;'>📝 Register Account</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #94a3b8; margin-bottom: 30px;'>Create your Smart Campus profile to get started</p>", unsafe_allow_html=True)

# Layout inside a card
col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    
    # Form fields
    full_name = st.text_input("👤 Full Name", placeholder="e.g. John Doe").strip()
    email = st.text_input("📧 Email Address", placeholder="e.g. john.doe@example.com").strip()
    
    # Role Selection
    role = st.selectbox("🎓 Campus Role", ["Student", "Faculty", "Admin"])
    
    # Department
    department = st.text_input("🏢 Department", placeholder="e.g. Computer Science (CSE)").strip()
    
    # Phone number
    phone = st.text_input("📞 Phone Number", placeholder="e.g. 9876543210").strip()
    
    # Password inputs
    password = st.text_input("🔒 Password", type="password", placeholder="Choose a strong password")
    confirm_password = st.text_input("🔒 Confirm Password", type="password", placeholder="Retype password")
    
    # Display password strength advice
    st.markdown(
        "<div style='font-size: 0.8rem; color: #94a3b8; margin: -5px 0 15px 0;'>"
        "Password must be at least 8 characters long and contain both letters and digits."
        "</div>",
        unsafe_allow_html=True
    )

    submit_btn = st.button("Create Account", key="register_submit_btn")
    
    if submit_btn:
        # Standard input validations
        if not full_name or not email or not department or not phone or not password or not confirm_password:
            st.error("⚠️ All fields are required.")
        elif not validate_email(email):
            st.error("⚠️ Please enter a valid email address.")
        elif find_user(email):
            st.error("❌ An account with this email already exists.")
        else:
            # Validate password strength
            is_strong, strength_msg = validate_password_strength(password)
            if not is_strong:
                st.error(f"❌ {strength_msg}")
            elif password != confirm_password:
                st.error("❌ Passwords do not match.")
            elif not re.match(r"^\+?[0-9\s\-]{8,15}$", phone) if 're' in globals() else not phone.isdigit():
                # Simple validation of phone
                st.error("❌ Please enter a valid phone number.")
            else:
                with st.spinner("Creating your profile..."):
                    hashed_pwd = hash_password(password)
                    new_user = {
                        "name": full_name,
                        "email": email,
                        "password": hashed_pwd,
                        "role": role,
                        "department": department,
                        "phone": phone,
                        "theme": "dark",
                        "notifications": True
                    }
                    create_user(new_user)
                    
                    # Log the registration
                    add_log(email, "Registration", f"New user account registered for {full_name} as {role}")
                    
                    st.success("🎉 Account created successfully! Redirecting to login...")
                    time.sleep(1.5)
                    redirect_to("pages/Login.py", "Login to your account")
                    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Simple nav suggestion
    st.markdown(
        "<div style='text-align: center; margin-top: 15px; color: #94a3b8;'>"
        "Already have an account? <a href='./Login' target='_self' style='color: #3b82f6; font-weight: 600; text-decoration: none;'>Login here</a>."
        "</div>",
        unsafe_allow_html=True
    )
