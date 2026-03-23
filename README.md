README for SJIT Rule-Based Chatbot
Project
Rule-based chatbot for St. Joseph's Institute Of Technology (SJIT), Chennai.

Tech stack:
Python 3.7+
Flask (web server, API)
HTML/CSS/JS frontend
rule engine in rules.py

Files:
app.py – Flask app (/ serves UI, /chat returns JSON response)
utilis.py – get_response(user_input) scoring and intent matching
rules.py – intent rules (keywords, patterns, priority, responses)
index.html – chat UI
style.css – UI styles
script.js – fetch + message handling
.venv – local Python environment
requirements.txt – dependencies (Flask)

Installation:
cd "C:\Users\bhuru\OneDrive\Desktop\VAC - ml\llm"

# create venv if missing
python -m venv .venv

# activate
& ".\.venv\Scripts\Activate.ps1"

# install deps
python -m pip install -r requirements.txt

Run:
python app.py

Usage:
 Type questions like:
   “How do I pay fees online?”
   “What B.Tech specializations are available?”
   “Number of students and staff?”
   "Tell me about placements”
 Input is matched using rules, patterns, and priority.
 localStorage retains chat history on refresh.
