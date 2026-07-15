import os
from dotenv import load_dotenv
from typing import List, Dict, Any

# Load environment variables
load_dotenv()

# Retrieve API Keys
OPENAI_KEY = os.getenv("OPENAI_API_KEY")
GOOGLE_KEY = os.getenv("GOOGLE_API_KEY")
GROQ_KEY = os.getenv("GROQ_API_KEY")

def get_active_provider() -> str:
    """Determine the active AI provider based on environment variables availability."""
    if GROQ_KEY and GROQ_KEY.strip():
        return "groq"
    elif GOOGLE_KEY and GOOGLE_KEY.strip():
        return "google"
    elif OPENAI_KEY and OPENAI_KEY.strip():
        return "openai"
    return "mock"

def get_system_prompt() -> str:
    """Return the base system instructions for the Campus AI Assistant."""
    return (
        "You are the Smart Campus AI Assistant, a helpful and knowledgeable guide for students, "
        "faculty, and administrators. You answer questions about courses, class schedules, "
        "academic procedures, assignments, campus amenities, and events. "
        "Keep your tone helpful, professional, and friendly. Be concise but informative."
    )

def generate_ai_response(prompt: str, chat_history: List[Dict[str, str]] = None) -> str:
    """
    Generate response from the active AI provider based on chat history.
    If no API keys are provided, falls back to a smart local mock mode.
    """
    provider = get_active_provider()
    
    if chat_history is None:
        chat_history = []
        
    # Format messages for OpenAI / Groq compatibility
    messages = [{"role": "system", "content": get_system_prompt()}]
    for msg in chat_history:
        role = "user" if msg.get("sender") == "User" else "assistant"
        messages.append({"role": role, "content": msg.get("message", "")})
    
    # Append the current prompt
    messages.append({"role": "user", "content": prompt})

    if provider == "groq":
        try:
            from groq import Groq
            client = Groq(api_key=GROQ_KEY)
            # Default model for Groq
            response = client.chat.completions.create(
                model="llama3-8b-8192",
                messages=messages,
                temperature=0.7,
                max_tokens=1024
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"⚠️ [Groq Error] Could not complete request. Details: {str(e)}. (Falling back to local simulation mode)."

    elif provider == "openai":
        try:
            from openai import OpenAI
            client = OpenAI(api_key=OPENAI_KEY)
            # Default model for OpenAI
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=messages,
                temperature=0.7,
                max_tokens=1024
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"⚠️ [OpenAI Error] Could not complete request. Details: {str(e)}. (Falling back to local simulation mode)."

    elif provider == "google":
        try:
            import google.generativeai as genai
            genai.configure(api_key=GOOGLE_KEY)
            model = genai.GenerativeModel(
                model_name="gemini-1.5-flash",
                system_instruction=get_system_prompt()
            )
            # Transform chat format for Gemini
            # Google API uses a parts structure: [{'role': 'user', 'parts': [...]}]
            gemini_history = []
            for msg in chat_history:
                role = "user" if msg.get("sender") == "User" else "model"
                gemini_history.append({
                    "role": role,
                    "parts": [msg.get("message", "")]
                })
            
            chat = model.start_chat(history=gemini_history)
            response = chat.send_message(prompt)
            return response.text
        except Exception as e:
            return f"⚠️ [Google Gemini Error] Could not complete request. Details: {str(e)}. (Falling back to local simulation mode)."

    else:
        # Fallback Mock Assistant
        prompt_lower = prompt.lower()
        
        # Check for matching campus queries
        if "hello" in prompt_lower or "hi" in prompt_lower:
            return (
                "Hello! I am your Smart Campus AI Assistant. How can I help you today? "
                "You can ask me about campus schedules, courses, or assignment trackers!"
            )
        elif "course" in prompt_lower or "class" in prompt_lower:
            return (
                "Our campus offers a wide variety of courses in Computer Science, Data Science, and Management. "
                "The core Computer Science (CSE) curriculum includes Algorithms, Database Systems, Web Development, "
                "and Artificial Intelligence. Let me know if you would like info on a specific course syllabus!"
            )
        elif "assignment" in prompt_lower or "homework" in prompt_lower:
            return (
                "You have 3 assignments pending this week:\n"
                "1. Database Systems Project (Due: Friday, 5:00 PM)\n"
                "2. Machine Learning Lab 3 (Due: Monday, 9:00 AM)\n"
                "3. Technical Writing Essay (Due: Wednesday, 11:59 PM)\n"
                "I can help you outline or draft content for any of these if you need!"
            )
        elif "attendance" in prompt_lower or "absent" in prompt_lower:
            return (
                "Your current average attendance across all registered courses is 84.5%. "
                "Remember, maintaining at least 75% attendance is required to qualify for final exams."
            )
        elif "help" in prompt_lower or "features" in prompt_lower:
            return (
                "Here are some examples of what you can ask me:\n"
                "- 'What are my pending assignments?'\n"
                "- 'Tell me about the Computer Science course details.'\n"
                "- 'What is the attendance policy?'\n"
                "- 'Draft an email request for leave to my professor.'\n"
                "\n*Note: To connect me to a live LLM model (Groq, OpenAI, or Google Gemini), "
                "please configure your API keys in the `.env` file.*"
            )
        else:
            return (
                f"I processed your query: '{prompt}'.\n\n"
                "As the Smart Campus AI Assistant, I'm here to guide you. "
                "Currently, I'm running in local Simulation Mode because no API keys have been set up. "
                "To unlock the full potential of LLM engines (like Llama 3, GPT-4, or Gemini 1.5), "
                "please add your API key (`GROQ_API_KEY`, `OPENAI_API_KEY`, or `GOOGLE_API_KEY`) to the `.env` file. "
                "How else can I assist you with your campus activities?"
            )
