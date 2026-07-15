import time
import streamlit as st
from utils.auth import require_auth, hash_password, check_password, validate_password_strength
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

st.markdown("<h1>⚙️ System Settings</h1>", unsafe_allow_html=True)
st.markdown("<p style='color: #94a3b8; margin-top: -10px; margin-bottom: 25px;'>Adjust your theme preferences and update credentials</p>", unsafe_allow_html=True)

# Grid Layout
col_theme, col_pwd = st.columns([1, 1])

with col_theme:
    st.markdown("### UI & Notifications")
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    
    # Theme Selection
    theme_options = ["dark", "light"]
    current_theme = st.session_state.get("theme", "dark")
    theme_idx = theme_options.index(current_theme) if current_theme in theme_options else 0
    
    selected_theme = st.selectbox(
        "🎨 Interface Theme Mode",
        options=["Dark Mode", "Light Mode"],
        index=0 if current_theme == "dark" else 1
    )
    new_theme = "dark" if selected_theme == "Dark Mode" else "light"
    
    # Notification Switch
    notifications_enabled = st.toggle("🔔 Campus Push Notifications", value=st.session_state.get("notifications", True))
    
    # Quick Info
    st.markdown(
        """
        <div style="font-size: 0.85rem; color: #94a3b8; margin-top: 15px;">
            Adjusting theme mode changes the layout background gradient, borders, and card colors. 
            Disabling notifications silences alerts on assignment deadlines.
        </div>
        """,
        unsafe_allow_html=True
    )
    
    save_prefs_btn = st.button("Save Preferences", key="save_prefs_btn")
    
    if save_prefs_btn:
        # Save to session and update user in database
        st.session_state.theme = new_theme
        st.session_state.notifications = notifications_enabled
        
        # Build update structure
        prefs = {
            "theme": new_theme,
            "notifications": notifications_enabled
        }
        success = update_user(user_email, prefs)
        if success:
            # Refresh user in session
            st.session_state.user = find_user(user_email)
            add_log(user_email, "Settings Update", f"Modified theme settings to {new_theme} and notifications to {notifications_enabled}")
            st.success("🎉 Preferences saved successfully!")
            time.sleep(1.0)
            st.rerun()
        else:
            st.error("❌ Failed to update preferences.")
            
    st.markdown('</div>', unsafe_allow_html=True)

with col_pwd:
    st.markdown("### Update Security Password")
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    
    current_pwd = st.text_input("Current Password", type="password", placeholder="Enter current password")
    new_pwd = st.text_input("New Password", type="password", placeholder="Choose new secure password")
    confirm_new_pwd = st.text_input("Confirm New Password", type="password", placeholder="Confirm new password")
    
    update_pwd_btn = st.button("Change Password", key="settings_update_pwd_btn")
    
    if update_pwd_btn:
        if not current_pwd or not new_pwd or not confirm_new_pwd:
            st.error("⚠️ All password fields must be filled.")
        elif new_pwd != confirm_new_pwd:
            st.error("❌ New passwords do not match.")
        elif current_pwd == new_pwd:
            st.error("❌ New password cannot be the same as current password.")
        else:
            # Fetch fresh user info to verify password
            fresh_user = find_user(user_email)
            if not fresh_user or not check_password(current_pwd, fresh_user.get("password", "")):
                st.error("❌ Incorrect current password.")
            else:
                # Check strength of the new password
                is_strong, strength_msg = validate_password_strength(new_pwd)
                if not is_strong:
                    st.error(f"❌ {strength_msg}")
                else:
                    with st.spinner("Updating password..."):
                        hashed_pwd = hash_password(new_pwd)
                        success = update_user(user_email, {"password": hashed_pwd})
                        if success:
                            # Refresh user in session
                            st.session_state.user = find_user(user_email)
                            add_log(user_email, "Password Change", "Successfully changed user password credentials")
                            st.success("🎉 Password updated successfully!")
                            time.sleep(1.0)
                            st.rerun()
                        else:
                            st.error("❌ Failed to update password details.")
                            
    st.markdown('</div>', unsafe_allow_html=True)
