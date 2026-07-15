from typing import Any
import os
import base64
import streamlit as st

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS_FILE = os.path.join(BASE_DIR, "assets", "css", "style.css")
LOGO_FILE = os.path.join(BASE_DIR, "assets", "logo.png")

def get_image_base64(filepath: str) -> str:
    """Read an image file and encode it as a base64 string for embedding in HTML/CSS."""
    if not os.path.exists(filepath):
        return ""
    with open(filepath, "rb") as f:
        data = f.read()
        return base64.b64encode(data).decode("utf-8")

def apply_custom_css() -> None:
    """Load and inject style.css style sheet into the Streamlit app. Supports light/dark mode overrides."""
    if os.path.exists(CSS_FILE):
        with open(CSS_FILE, "r") as f:
            css_content = f.read()
            
        # Determine active theme overrides
        theme = st.session_state.get("theme", "dark")
        if theme == "light":
            # Adjust global backgrounds and override glass-card to glass-card-light
            css_override = """
            <style>
            :root {
                --text-color: #0f172a;
                --bg-gradient: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%);
            }
            .stApp {
                background: var(--bg-gradient-light) !important;
                color: var(--text-light) !important;
            }
            .glass-card {
                background: rgba(255, 255, 255, 0.65) !important;
                border: 1px solid rgba(0, 0, 0, 0.08) !important;
                color: #0f172a !important;
            }
            .chat-bubble-ai {
                background: rgba(0, 0, 0, 0.05) !important;
                color: #0f172a !important;
                border: 1px solid rgba(0, 0, 0, 0.04) !important;
            }
            /* Adjust input and labels color for light mode */
            .stMarkdown, p, h1, h2, h3, h4, h5, h6, label, div[data-baseweb="select"] {
                color: #0f172a !important;
            }
            </style>
            """
        else:
            css_override = """
            <style>
            :root {
                --text-color: #f8fafc;
                --bg-gradient: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
            }
            .stApp {
                background: var(--bg-gradient-dark) !important;
                color: var(--text-dark) !important;
            }
            .stMarkdown, p, h1, h2, h3, h4, h5, h6, label {
                color: #f8fafc !important;
            }
            </style>
            """
            
        # Inject standard style.css contents and overrides
        st.markdown(f"<style>{css_content}</style>", unsafe_allow_html=True)
        st.markdown(css_override, unsafe_allow_html=True)

def render_sidebar_header() -> None:
    """Renders the logo and app title on the Streamlit sidebar."""
    logo_b64 = get_image_base64(LOGO_FILE)
    if logo_b64:
        st.sidebar.markdown(
            f"""
            <div style="display: flex; align-items: center; gap: 15px; margin-bottom: 25px; padding: 10px 0;">
                <img src="data:image/png;base64,{logo_b64}" width="50" style="border-radius: 10px; box-shadow: 0 4px 10px rgba(59, 130, 246, 0.3);"/>
                <div>
                    <h2 style="margin: 0; font-size: 1.3rem; font-weight: 700; color: #3b82f6;">Smart Campus</h2>
                    <span style="font-size: 0.8rem; color: #94a3b8; font-weight: 500; text-transform: uppercase;">AI Portal</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
    else:
        st.sidebar.markdown("# 🎓 Smart Campus AI")

    # Render User Info Card in Sidebar if Logged In
    if st.session_state.get("authenticated") and st.session_state.get("user"):
        user = st.session_state.user
        st.sidebar.markdown(
            f"""
            <div style="background: rgba(255, 255, 255, 0.03); border: 1px solid rgba(255, 255, 255, 0.05); border-radius: 12px; padding: 12px; margin-bottom: 20px;">
                <div style="font-size: 0.85rem; color: #94a3b8;">Logged in as:</div>
                <div style="font-weight: 600; color: #3b82f6; font-size: 1rem;">{user.get('name', 'User')}</div>
                <div style="font-size: 0.75rem; color: #64748b;">{user.get('email', '')}</div>
                <div style="display: inline-block; margin-top: 8px; font-size: 0.75rem; padding: 2px 8px; border-radius: 12px; background: rgba(59, 130, 246, 0.15); color: #3b82f6; font-weight: 600;">
                    {user.get('role', 'Student')}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

def render_kpi_card(title: str, value: Any, icon: str = "📈", color: str = "#3b82f6") -> str:
    """Return HTML markup string representing a stylized KPI metric card."""
    card_html = f"""
    <div class="glass-card" style="margin-bottom: 15px; border-left: 4px solid {color}; padding: 20px 15px;">
        <div style="display: flex; justify-content: space-between; align-items: center;">
            <div>
                <span class="metric-label" style="font-size: 0.8rem; color: #94a3b8; display: block; margin-bottom: 5px;">{title}</span>
                <span class="metric-val" style="font-size: 1.8rem; font-weight: 700; color: {color}; margin: 0; line-height: 1;">{value}</span>
            </div>
            <div style="font-size: 2.2rem; background: rgba(255, 255, 255, 0.03); width: 50px; height: 50px; display: flex; align-items: center; justify-content: center; border-radius: 10px;">
                {icon}
            </div>
        </div>
    </div>
    """
    return card_html
