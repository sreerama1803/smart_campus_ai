import re
import bcrypt
import streamlit as st

# Monkey-patch streamlit for backwards compatibility with versions < 1.27.0
if not hasattr(st, "rerun"):
    st.rerun = st.experimental_rerun

from typing import Dict, Any, Tuple, Optional
from utils.database import find_user, add_log

def hash_password(password: str) -> str:
    """Hash a password using bcrypt."""
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode("utf-8"), salt)
    return hashed.decode("utf-8")

def check_password(password: str, hashed_password: str) -> bool:
    """Verify a password against its bcrypt hash."""
    try:
        return bcrypt.checkpw(password.encode("utf-8"), hashed_password.encode("utf-8"))
    except Exception:
        return False

def validate_email(email: str) -> bool:
    """Validate email format using regular expressions."""
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email.strip()))

def validate_password_strength(password: str) -> Tuple[bool, str]:
    """Check password strength (min 8 chars, 1 letter, 1 digit)."""
    if len(password) < 8:
        return False, "Password must be at least 8 characters long."
    if not re.search(r"[A-Za-z]", password):
        return False, "Password must contain at least one letter."
    if not re.search(r"\d", password):
        return False, "Password must contain at least one digit."
    return True, "Strong password."

def init_session() -> None:
    """Initialize essential session state parameters if they do not exist."""
    if "authenticated" not in st.session_state:
        st.session_state.authenticated = False
    if "user" not in st.session_state:
        st.session_state.user = None
    if "theme" not in st.session_state:
        st.session_state.theme = "dark"
    if "notifications" not in st.session_state:
        st.session_state.notifications = True
    if "remember_me" not in st.session_state:
        st.session_state.remember_me = False

def redirect_to(page_path: str, label: str = "Proceed") -> None:
    """
    Safely redirect to another page.
    Uses st.switch_page if supported (Streamlit >= 1.31.0), 
    otherwise falls back to a descriptive markdown navigation link.
    """
    clean_name = page_path.replace("pages/", "").replace(".py", "")
    if hasattr(st, "switch_page"):
        try:
            st.switch_page(page_path)
            st.stop()
        except Exception:
            pass
            
    # Fallback to absolute relative anchor tag (works in older Streamlit versions)
    st.markdown(f"### [👉 {label}](./{clean_name})", unsafe_allow_html=True)
    st.stop()

def login_user(email: str, password: str, remember_me: bool = False) -> Tuple[bool, str]:
    """Authenticate user and set up session state."""
    user = find_user(email)
    if not user:
        return False, "No account found with this email."
    
    if not check_password(password, user.get("password", "")):
        return False, "Invalid password. Please try again."
    
    # Store authenticated user info in session
    st.session_state.authenticated = True
    st.session_state.user = user
    st.session_state.remember_me = remember_me
    
    # If the user settings exist, restore theme preferences
    if "theme" in user:
        st.session_state.theme = user["theme"]
    if "notifications" in user:
        st.session_state.notifications = user.get("notifications", True)

    # Log successful login
    add_log(user["email"], "Login", f"Successfully logged in (role: {user['role']})")
    
    return True, "Login successful!"

def logout_user() -> None:
    """Clear session variables and redirect to login page."""
    if st.session_state.get("authenticated") and st.session_state.get("user"):
        email = st.session_state.user.get("email")
        add_log(email, "Logout", "User logged out successfully")
        
    st.session_state.authenticated = False
    st.session_state.user = None
    redirect_to("pages/Login.py", "Go to Login")

def require_auth() -> None:
    """Guard rails for authenticated pages. Redirects to Login if not logged in."""
    init_session()
    if not st.session_state.get("authenticated"):
        st.warning("🔒 Access Denied. Please login first.")
        redirect_to("pages/Login.py", "Go to Login Page")

def require_guest() -> None:
    """Guard rails for authentication pages. Redirects to Dashboard if already logged in."""
    init_session()
    if st.session_state.get("authenticated"):
        st.info("🎉 Already logged in.")
        redirect_to("pages/Dashboard.py", "Go to Dashboard")
