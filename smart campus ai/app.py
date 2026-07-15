import streamlit as st
from utils.auth import init_session
from utils.helpers import apply_custom_css

# Page Configuration (Must be the first Streamlit command)
st.set_page_config(
    page_title="Smart Campus AI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize Session State
init_session()

# Apply Global Design System & Custom styling
apply_custom_css()

# Configure Multi-page Navigation routing
login_page = st.Page("pages/Login.py", title="Login", icon="🔑", default=not st.session_state.authenticated)
register_page = st.Page("pages/Register.py", title="Register", icon="📝")
dashboard_page = st.Page("pages/Dashboard.py", title="Dashboard", icon="📊", default=st.session_state.authenticated)
profile_page = st.Page("pages/Profile.py", title="Profile", icon="👤")
settings_page = st.Page("pages/Settings.py", title="Settings", icon="⚙️")

# Create modern navigation structure
if st.session_state.authenticated:
    pg = st.navigation(
        {
            "Workspace": [dashboard_page],
            "Account": [profile_page, settings_page]
        }
    )
else:
    pg = st.navigation(
        {
            "Authentication": [login_page, register_page]
        }
    )

# Execute the selected page
pg.run()
