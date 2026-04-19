from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Chatbot is running successfully 🚀"

# chatbot logic
def chatbot_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input:
        return "Hi! Welcome to our service 😊"
    elif "price" in user_input:
        return "Our price starts from ₹999"
    elif "help" in user_input:
        return "Sure! I can help you with services and pricing."
    elif "bye" in user_input:
        return "Thank you! Visit again 👋"
    else:
        return "Sorry, I didn't understand."

# API route
@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_message = data["message"]
    reply = chatbot_response(user_message)
    return jsonify({"reply": reply})

# run server
if __name__ == "__main__":
    app.run(debug=True)