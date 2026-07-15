import time
import streamlit as st
from utils.auth import require_auth
from utils.database import update_user, add_log, find_user
from utils.helpers import render_sidebar_header, apply_custom_css

# Enforce login
require_auth()

# Apply CSS styling
apply_custom_css()

# Render logo in sidebar
render_sidebar_header()

# Current User Information
user = st.session_state.user
user_email = user.get("email", "")

st.markdown("<h1>👤 User Profile Settings</h1>", unsafe_allow_html=True)
st.markdown("<p style='color: #94a3b8; margin-top: -10px; margin-bottom: 25px;'>Manage your personal information and campus identity</p>", unsafe_allow_html=True)

# Grid Layout
col_left, col_right = st.columns([1, 1.8])

with col_left:
    st.markdown("### Profile Card")
    st.markdown('<div class="glass-card" style="text-align: center;">', unsafe_allow_html=True)
    
    # Initials for avatar
    initials = "".join([part[0].upper() for part in user.get("name", "User").split() if part])[:2]
    
    st.markdown(
        f"""
        <div style="margin: 0 auto 20px auto; width: 120px; height: 120px; border-radius: 50%; background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%); display: flex; align-items: center; justify-content: center; font-size: 3rem; font-weight: 700; color: white; border: 4px solid rgba(255,255,255,0.1); box-shadow: 0 8px 24px rgba(59, 130, 246, 0.3);">
            {initials}
        </div>
        <h3 style="margin: 0; font-size: 1.4rem; font-weight: 700;">{user.get('name')}</h3>
        <p style="color: #3b82f6; font-weight: 600; margin: 4px 0 15px 0; font-size: 0.95rem; text-transform: uppercase; letter-spacing: 1px;">{user.get('role')}</p>
        
        <div style="text-align: left; border-top: 1px solid rgba(255,255,255,0.06); padding-top: 15px; font-size: 0.9rem;">
            <div style="margin-bottom: 10px;">
                <span style="color: #64748b; display: block; font-size: 0.8rem; text-transform: uppercase;">Email Address</span>
                <span style="font-weight: 500;">{user_email}</span>
            </div>
            <div style="margin-bottom: 10px;">
                <span style="color: #64748b; display: block; font-size: 0.8rem; text-transform: uppercase;">Department</span>
                <span style="font-weight: 500;">{user.get('department')}</span>
            </div>
            <div style="margin-bottom: 10px;">
                <span style="color: #64748b; display: block; font-size: 0.8rem; text-transform: uppercase;">Phone Number</span>
                <span style="font-weight: 500;">{user.get('phone')}</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.markdown('</div>', unsafe_allow_html=True)

with col_right:
    st.markdown("### Edit Personal Details")
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    
    # Edit details form
    new_name = st.text_input("Name", value=user.get("name", ""))
    new_dept = st.text_input("Department", value=user.get("department", ""))
    new_phone = st.text_input("Phone Number", value=user.get("phone", ""))
    
    save_btn = st.button("Save Changes", key="profile_save_btn")
    
    if save_btn:
        if not new_name or not new_dept or not new_phone:
            st.error("⚠️ All fields must be filled.")
        else:
            # Build update dict
            update_data = {
                "name": new_name,
                "department": new_dept,
                "phone": new_phone
            }
            success = update_user(user_email, update_data)
            if success:
                # Reload user in session
                updated_user = find_user(user_email)
                st.session_state.user = updated_user
                
                # Log action
                add_log(user_email, "Profile Update", "Updated name, department, or phone number info")
                
                st.success("🎉 Profile updated successfully!")
                time.sleep(1.2)
                st.rerun()
            else:
                st.error("❌ Failed to update profile details.")
                
    st.markdown('</div>', unsafe_allow_html=True)
