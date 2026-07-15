import os
import json
from typing import List, Dict, Any, Optional

# Define database file paths relative to the project root
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
USERS_FILE = os.path.join(BASE_DIR, "database", "users.json")
CHATS_FILE = os.path.join(BASE_DIR, "database", "chats.json")
LOGS_FILE = os.path.join(BASE_DIR, "database", "logs.json")

# Ensure files and directory exist
os.makedirs(os.path.join(BASE_DIR, "database"), exist_ok=True)
for filepath in [USERS_FILE, CHATS_FILE, LOGS_FILE]:
    if not os.path.exists(filepath):
        with open(filepath, "w") as f:
            json.dump([], f)

# ----------------- USERS STORAGE HELPERS -----------------

def load_users() -> List[Dict[str, Any]]:
    """Load all users from the users.json database file."""
    try:
        with open(USERS_FILE, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_users(users: List[Dict[str, Any]]) -> None:
    """Save the list of users back to users.json."""
    with open(USERS_FILE, "w") as f:
        json.dump(users, f, indent=4)

def find_user(email: str) -> Optional[Dict[str, Any]]:
    """Find a user in the database by email address (case-insensitive)."""
    users = load_users()
    email_lower = email.strip().lower()
    for user in users:
        if user.get("email", "").strip().lower() == email_lower:
            return user
    return None

def create_user(user_data: Dict[str, Any]) -> Dict[str, Any]:
    """Create a new user and add to the database."""
    users = load_users()
    
    # Calculate next ID
    next_id = 1
    if users:
        next_id = max(user.get("id", 0) for user in users) + 1
        
    user_data["id"] = next_id
    # Clean email
    user_data["email"] = user_data["email"].strip().lower()
    users.append(user_data)
    save_users(users)
    return user_data

def update_user(email: str, user_data: Dict[str, Any]) -> bool:
    """Update user information in the database."""
    users = load_users()
    email_lower = email.strip().lower()
    for i, user in enumerate(users):
        if user.get("email", "").strip().lower() == email_lower:
            # Maintain ID and email and password if not modified
            updated_info = user.copy()
            updated_info.update(user_data)
            updated_info["id"] = user["id"]
            updated_info["email"] = user["email"]  # Email should not change during edit profile
            users[i] = updated_info
            save_users(users)
            return True
    return False

def delete_user(email: str) -> bool:
    """Delete a user from the database by email."""
    users = load_users()
    email_lower = email.strip().lower()
    initial_len = len(users)
    users = [user for user in users if user.get("email", "").strip().lower() != email_lower]
    if len(users) < initial_len:
        save_users(users)
        return True
    return False


# ----------------- CHATS STORAGE HELPERS -----------------

def load_chats() -> List[Dict[str, Any]]:
    """Load all chat history from chats.json."""
    try:
        with open(CHATS_FILE, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_chats(chats: List[Dict[str, Any]]) -> None:
    """Save all chat history to chats.json."""
    with open(CHATS_FILE, "w") as f:
        json.dump(chats, f, indent=4)

def get_user_chats(email: str) -> List[Dict[str, Any]]:
    """Retrieve chat history list for a specific user email."""
    chats = load_chats()
    email_lower = email.strip().lower()
    user_chats = []
    for chat in chats:
        if chat.get("email", "").strip().lower() == email_lower:
            user_chats.append(chat)
    return user_chats

def add_chat_message(email: str, sender: str, text: str) -> None:
    """Append a new chat message to a user's log."""
    chats = load_chats()
    email_lower = email.strip().lower()
    
    # We find if user already has a session or append direct message
    import datetime
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    chats.append({
        "email": email_lower,
        "sender": sender,  # "User" or "AI"
        "message": text,
        "timestamp": timestamp
    })
    save_chats(chats)

def clear_user_chats(email: str) -> None:
    """Clear chat history for a specific user."""
    chats = load_chats()
    email_lower = email.strip().lower()
    filtered_chats = [chat for chat in chats if chat.get("email", "").strip().lower() != email_lower]
    save_chats(filtered_chats)


# ----------------- LOGS STORAGE HELPERS -----------------

def load_logs() -> List[Dict[str, Any]]:
    """Load all activity logs from logs.json."""
    try:
        with open(LOGS_FILE, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_logs(logs: List[Dict[str, Any]]) -> None:
    """Save activity logs to logs.json."""
    with open(LOGS_FILE, "w") as f:
        json.dump(logs, f, indent=4)

def add_log(email: str, action: str, details: str) -> None:
    """Record a system log entry."""
    logs = load_logs()
    import datetime
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    logs.append({
        "email": email.strip().lower() if email else "system",
        "action": action,
        "details": details,
        "timestamp": timestamp
    })
    # Keep only the last 1000 logs for efficiency
    if len(logs) > 1000:
        logs = logs[-1000:]
    save_logs(logs)

def get_user_logs(email: str) -> List[Dict[str, Any]]:
    """Get logs filtered by user email, ordered from most recent to oldest."""
    logs = load_logs()
    email_lower = email.strip().lower()
    user_logs = [log for log in logs if log.get("email", "").strip().lower() == email_lower]
    user_logs.reverse()
    return user_logs
