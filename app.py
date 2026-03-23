from utilis import get_response
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    message = data.get("message", "")
    response = get_response(message)
    return jsonify({"response": response})

if __name__ == "__main__":
    # allow running as console fallback if no Flask installed
    try:
        app.run(debug=True, host="0.0.0.0", port=5000)
    except Exception:
        print("Rule-Based Chatbot (Type 'exit' to stop)\n")
        while True:
            user_input = input("You: ")

            if user_input.lower() == "exit":
                print("Bot: Goodbye!")
                break

            response = get_response(user_input)
            print("Bot:", response)