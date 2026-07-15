import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from utils.auth import require_auth, logout_user
from utils.database import get_user_chats, add_chat_message, clear_user_chats, get_user_logs, add_log
from utils.ai import generate_ai_response, get_active_provider
from utils.helpers import render_sidebar_header, apply_custom_css, render_kpi_card

# Enforce login
require_auth()

# Apply CSS styling
apply_custom_css()

# Render logo in sidebar
render_sidebar_header()

# Handle logout button in sidebar
st.sidebar.markdown("---")
if st.sidebar.button("🚪 Log Out", key="sidebar_logout_btn"):
    logout_user()

# Current User Information
user = st.session_state.user
user_name = user.get("name", "User")
user_role = user.get("role", "Student")
user_dept = user.get("department", "General")
user_email = user.get("email", "")

# Header Welcome Card
st.markdown(
    f"""
    <div class="glass-card" style="margin-bottom: 25px;">
        <h1 style="margin: 0; font-size: 2.2rem; font-weight: 800;">Welcome back, <span class="gradient-text">{user_name}</span>! 👋</h1>
        <p style="color: #94a3b8; margin: 5px 0 0 0; font-size: 1.1rem;">Campus role: <b>{user_role}</b> | Department: <b>{user_dept}</b></p>
    </div>
    """,
    unsafe_allow_html=True
)

# Statistics KPI Section
st.subheader("📊 Campus Key Metrics")

# Set up grid of stats cards
kpi1, kpi2, kpi3, kpi4, kpi5, kpi6 = st.columns(6)

# Metric values vary slightly based on user role to feel personalized
if user_role == "Admin":
    stats = {
        "students": "1,240",
        "faculty": "84",
        "courses": "36",
        "attendance": "92.4%",
        "assignments": "1,842",
        "performance": "A- (3.65)"
    }
elif user_role == "Faculty":
    stats = {
        "students": "142",
        "faculty": "Dept (12)",
        "courses": "3 Active",
        "attendance": "88.2%",
        "assignments": "48 Pending",
        "performance": "B+ (3.42)"
    }
else:  # Student
    stats = {
        "students": "Class (60)",
        "faculty": "7 Instructors",
        "courses": "6 Registered",
        "attendance": "84.5%",
        "assignments": "3 Pending",
        "performance": "A (3.82)"
    }

with kpi1:
    st.markdown(render_kpi_card("Total Students", stats["students"], "👥", "#3b82f6"), unsafe_allow_html=True)
with kpi2:
    st.markdown(render_kpi_card("Faculty Staff", stats["faculty"], "👨‍🏫", "#10b981"), unsafe_allow_html=True)
with kpi3:
    st.markdown(render_kpi_card("Active Courses", stats["courses"], "📚", "#f59e0b"), unsafe_allow_html=True)
with kpi4:
    st.markdown(render_kpi_card("Attendance", stats["attendance"], "📅", "#ec4899"), unsafe_allow_html=True)
with kpi5:
    st.markdown(render_kpi_card("Assignments", stats["assignments"], "📝", "#8b5cf6"), unsafe_allow_html=True)
with kpi6:
    st.markdown(render_kpi_card("Performance", stats["performance"], "🏆", "#06b6d4"), unsafe_allow_html=True)

# Main Dashboard Content layout
left_col, right_col = st.columns([1.1, 1.0])

# --- LEFT COLUMN: Charts, Profile Summary & Logs ---
with left_col:
    # 1. Profile Summary Card
    st.markdown("### 👤 Profile Summary")
    st.markdown(
        f"""
        <div class="glass-card" style="padding: 20px;">
            <div style="display: flex; align-items: center; gap: 20px;">
                <div style="font-size: 3rem; background: rgba(59, 130, 246, 0.1); border-radius: 50%; width: 80px; height: 80px; display: flex; align-items: center; justify-content: center; border: 2px solid #3b82f6;">
                    👤
                </div>
                <div>
                    <h3 style="margin: 0; font-size: 1.2rem; font-weight: 700;">{user_name}</h3>
                    <span style="color: #64748b; font-size: 0.85rem; display: block; margin-top: 2px;">{user_email}</span>
                    <span style="color: #94a3b8; font-size: 0.85rem; display: block;">Department of {user_dept}</span>
                    <div style="display: flex; gap: 10px; margin-top: 8px;">
                        <span style="font-size: 0.75rem; background: rgba(16, 185, 129, 0.15); color: #10b981; padding: 2px 8px; border-radius: 12px; font-weight: 600;">Active Session</span>
                        <span style="font-size: 0.75rem; background: rgba(245, 158, 11, 0.15); color: #f59e0b; padding: 2px 8px; border-radius: 12px; font-weight: 600;">{user_role} Privilege</span>
                    </div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    # 2. Plotly Charts Card
    st.markdown("### 📈 Academic Analytics")
    st.markdown('<div class="glass-card" style="padding: 15px;">', unsafe_allow_html=True)
    
    chart_tab1, chart_tab2 = st.tabs(["Performance Trend", "Attendance Distribution"])
    
    # Theme configuration for Plotly
    plotly_template = "plotly_dark" if st.session_state.get("theme", "dark") == "dark" else "plotly_white"
    theme_colors = ["#3b82f6", "#10b981", "#f59e0b", "#ec4899", "#8b5cf6"]
    
    with chart_tab1:
        # GPA / performance over time
        df_gpa = pd.DataFrame({
            "Semester": ["Sem 1", "Sem 2", "Sem 3", "Sem 4", "Sem 5"],
            "GPA": [3.42, 3.55, 3.61, 3.75, 3.82] if user_role == "Student" else [3.21, 3.34, 3.40, 3.42, 3.45]
        })
        fig_gpa = px.line(
            df_gpa, x="Semester", y="GPA", 
            title="Cumulative Grade Point Average (GPA) Progression",
            markers=True,
            color_discrete_sequence=[theme_colors[0]]
        )
        fig_gpa.update_layout(
            template=plotly_template,
            margin=dict(l=40, r=40, t=40, b=40),
            height=280,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )
        st.plotly_chart(fig_gpa, use_container_width=True)
        
    with chart_tab2:
        # Attendance compared to department averages
        df_att = pd.DataFrame({
            "Category": ["Your Attendance", "Dept Target", "Dept Average"],
            "Percentage": [84.5, 75.0, 88.2] if user_role == "Student" else [88.2, 75.0, 85.0]
        })
        fig_att = px.bar(
            df_att, x="Category", y="Percentage",
            color="Category",
            color_discrete_map={
                "Your Attendance": theme_colors[0],
                "Dept Target": theme_colors[3],
                "Dept Average": theme_colors[1]
            },
            title="Attendance Comparison Analysis"
        )
        fig_att.update_layout(
            template=plotly_template,
            margin=dict(l=40, r=40, t=40, b=40),
            height=280,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            showlegend=False
        )
        st.plotly_chart(fig_att, use_container_width=True)
        
    st.markdown('</div>', unsafe_allow_html=True)
    
    # 3. Recent Activity Widget
    st.markdown("### 🔔 Recent System Activity")
    st.markdown('<div class="glass-card" style="padding: 15px; max-height: 250px; overflow-y: auto;">', unsafe_allow_html=True)
    logs = get_user_logs(user_email)[:4]
    if logs:
        for log in logs:
            st.markdown(
                f"""
                <div style="border-bottom: 1px solid rgba(255,255,255,0.05); padding: 8px 0; font-size: 0.85rem;">
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <span style="font-weight: 600; color: #3b82f6;">{log.get('action')}</span>
                        <span style="color: #64748b; font-size: 0.75rem;">{log.get('timestamp')}</span>
                    </div>
                    <div style="color: #94a3b8; margin-top: 3px;">{log.get('details')}</div>
                </div>
                """,
                unsafe_allow_html=True
            )
    else:
        st.markdown("<p style='color: #64748b; font-size: 0.9rem; text-align: center; padding: 20px 0;'>No recent activities logged.</p>", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)


# --- RIGHT COLUMN: Campus AI Chat Assistant ---
with right_col:
    st.markdown("### 🤖 Campus AI Assistant")
    
    active_prov = get_active_provider()
    provider_labels = {
        "openai": "OpenAI GPT Engine",
        "google": "Google Gemini Engine",
        "groq": "Groq Llama Engine",
        "mock": "Simulation Mode (Local)"
    }
    
    # Active AI status banner
    status_color = "#3b82f6" if active_prov != "mock" else "#f59e0b"
    st.markdown(
        f"""
        <div style="background: rgba(255, 255, 255, 0.02); border: 1px solid rgba(255,255,255,0.05); border-left: 4px solid {status_color}; border-radius: 8px; padding: 8px 12px; margin-bottom: 15px; font-size: 0.8rem; display: flex; justify-content: space-between; align-items: center;">
            <span>Active Model: <b>{provider_labels[active_prov]}</b></span>
            <span style="width: 8px; height: 8px; background: {status_color}; border-radius: 50%; display: inline-block;"></span>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    # Clear and Chat Area container
    chat_card_placeholder = st.container()
    
    # Bottom layout for chat input and clears
    with chat_card_placeholder:
        st.markdown('<div class="glass-card" style="padding: 20px; min-height: 480px; max-height: 520px; overflow-y: auto; display: flex; flex-direction: column;">', unsafe_allow_html=True)
        
        # Load user chat history
        chat_history = get_user_chats(user_email)
        
        # Display bubbles
        if chat_history:
            st.markdown('<div class="chat-container">', unsafe_allow_html=True)
            for chat in chat_history:
                bubble_class = "chat-bubble-user" if chat["sender"] == "User" else "chat-bubble-ai"
                sender_label = "👤 You" if chat["sender"] == "User" else "🤖 Campus AI"
                st.markdown(
                    f"""
                    <div style="font-size: 0.75rem; color: #64748b; margin-bottom: 2px; align-self: {'flex-end' if chat['sender'] == 'User' else 'flex-start'};">
                        {sender_label} ({chat.get('timestamp', '').split(' ')[1] if ' ' in chat.get('timestamp', '') else ''})
                    </div>
                    <div class="chat-bubble {bubble_class}">
                        {chat['message']}
                    </div>
                    """,
                    unsafe_allow_html=True
                )
            st.markdown('</div>', unsafe_allow_html=True)
        else:
            st.markdown(
                """
                <div style="text-align: center; color: #64748b; padding: 120px 20px 0 20px;">
                    <span style="font-size: 3rem; display: block; margin-bottom: 15px;">🎓</span>
                    <h4>Ask me anything!</h4>
                    <p style="font-size: 0.85rem; max-width: 300px; margin: 0 auto; color: #94a3b8;">
                        Ask about course details, pending assignments, attendance, or ask me to draft a sample leave request email.
                    </p>
                </div>
                """,
                unsafe_allow_html=True
            )
            
        st.markdown('</div>', unsafe_allow_html=True)

    # Input text using native Streamlit chat input
    user_query = st.chat_input("Ask the Campus AI...", key="campus_chat_input_query")
    
    if user_query:
        # Append User Message to history
        add_chat_message(user_email, "User", user_query)
        add_log(user_email, "AI Interaction", f"Asked: '{user_query[:35]}...'")
        
        # Generate Response
        with st.spinner("Thinking..."):
            # Load updated history to include current message context
            current_history = get_user_chats(user_email)
            response = generate_ai_response(user_query, current_history[:-1])
            
            # Save AI Response
            add_chat_message(user_email, "AI", response)
            
        # Rerun to redraw the chat feed
        st.rerun()

    # Clear chat utility button
    col_clear, col_spacer = st.columns([1.5, 3])
    with col_clear:
        if st.button("🧹 Clear Chat History", key="clear_chat_history_btn"):
            clear_user_chats(user_email)
            add_log(user_email, "AI Interaction", "Cleared chat history")
            st.success("Chat history cleared!")
            time.sleep(0.8)
            st.rerun()
