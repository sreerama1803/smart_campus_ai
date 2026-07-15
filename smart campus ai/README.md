# 🎓 Smart Campus AI

Smart Campus AI is a production-grade, highly responsive, and beautiful multi-page web application built with **Streamlit** and **Python**. It features a modern design system including glassmorphism layouts, glowing gradient metrics cards, interactive Plotly data visualizations, secure credential storage via bcrypt password hashing, and a pluggable AI Assistant powered by OpenAI, Google Gemini, or Groq APIs (with a smart fallback simulator).

---

## 🚀 Key Features

*   **Secure Authentication**: Multi-role support (Student, Faculty, Admin) with password verification powered by `bcrypt`. Session guardrails protect pages.
*   **Intuitive Dashboard**: KPI statistics metrics, activity logging, profile summary, and user-tailored metrics.
*   **AI Chat Assistant**: Pluggable memory-capable assistant supporting Groq, OpenAI, and Gemini. Falls back to simulated conversational guidance if API keys are not provided.
*   **Aesthetics and Styling**: Interconnected layout, glassmorphic containers, smooth interactive transitions, and customizable interface modes (Dark vs Light theme).
*   **Interactive Analytics**: Data visualization trends using Plotly charts.
*   **Profile & Settings Panel**: Edit user credentials, toggle settings preferences, and execute password updates.

---

## 📁 Project Structure

```text
SmartCampusAI/
│
├── app.py                  # Main entry point and navigation routing guard
├── requirements.txt        # Application python dependencies
├── .env                    # Active configurations (API keys & sessions)
├── .env.example            # Sample configuration layout template
├── README.md               # Setup and development documentation
├── .gitignore              # Ignored local structures
│
├── pages/                  # Streamlit Multi-page structure
│   ├── Login.py            # User authentication interface
│   ├── Register.py         # User account sign-up form
│   ├── Dashboard.py        # Central data portal & AI Chat widget
│   ├── Profile.py          # View/edit user profile attributes
│   └── Settings.py         # Interface preferences & password change form
│
├── database/               # Local JSON NoSQL storage directory
│   ├── users.json          # User profiles database
│   ├── chats.json          # Chat session history ledger
│   └── logs.json           # Action audit logging
│
├── assets/                 # Graphics & styling assets
│   ├── logo.png            # Application logo
│   └── css/
│       └── style.css       # Design system tokens and styles
│
└── utils/                  # Core modules
    ├── auth.py             # Security, validations, and session state guards
    ├── database.py         # JSON storage load/save database handlers
    ├── ai.py               # Configurable AI LLM engine queries
    └── helpers.py          # Custom CSS injectors & HTML UI block builders
```

---

## 🛠️ Installation & Setup

Follow these simple steps to set up and run the application locally.

### 1. Prerequisites
Ensure you have **Python 3.8+** installed.

### 2. Clone the Repository & Create Virtual Environment
Create a clean environment inside the project directory:

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
Run the command to install all mandatory requirements:
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Copy the `.env.example` file to create a local `.env` configuration:
```bash
# Windows
copy .env.example .env

# macOS / Linux
cp .env.example .env
```

Open the `.env` file and insert your API keys to enable live AI Chat features:
```text
GROQ_API_KEY=your_groq_api_key
GOOGLE_API_KEY=your_gemini_api_key
OPENAI_API_KEY=your_openai_api_key
SECRET_KEY=generate_some_secure_key
SESSION_TIMEOUT=30
```
*Note: If no API keys are supplied, the application automatically defaults to an interactive Simulation Mode.*

---

## 🏃 Run the Application

Launch the Streamlit web server:
```bash
streamlit run app.py
```
The application will start and open automatically in your browser at `http://localhost:8501`.

---

## 🌐 Deployment Guide

This repository is compatible with **Streamlit Community Cloud**, **Render**, and **Railway**.

### Deploying on Streamlit Cloud
1. Push your repository to GitHub.
2. Visit [Streamlit Share](https://share.streamlit.io/) and log in.
3. Click **New app**, select your repository, branch, and set main file path to `app.py`.
4. In **Advanced Settings**, copy your `.env` key-value pairs into the **Secrets** manager:
   ```toml
   GROQ_API_KEY="your_actual_key"
   SECRET_KEY="your_secret_key"
   ```
5. Click **Deploy!**

---

## 🔒 Security Practices

1. **Password Protection**: Passwords are never stored in plain text. They are hashed using `bcrypt` salting.
2. **Key Exclusions**: API credentials are loaded dynamically from environment files. The `.env` file is excluded from repository commits via `.gitignore`.
3. **Session Guards**: Every profile or analytics page checks the authentication status of the browser. Unauthenticated requests are immediately locked out and redirected back to login.

---

## 📸 Screenshots (Placeholders)
Dashboard interface showing metric counters, performance graphs, and assistant chat widgets:
![Smart Campus Dashboard](assets/logo.png)

---

## 📄 License
This project is licensed under the MIT License - see the LICENSE details for info.
