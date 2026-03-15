from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
import json
import os

app = Flask(__name__)

# Gemini API
genai.configure(api_key="AIzaSyCk0M87laaBBVCsN5lnJnNx1jDynxLppjE")

model = genai.GenerativeModel("gemini-2.5-flash")

HISTORY_FILE = "history.json"

user_session = {"awaiting_order_number": False}


# Load history
def load_history():

    if not os.path.exists(HISTORY_FILE):
        return []

    with open(HISTORY_FILE, "r") as file:
        return json.load(file)


# Save history
def save_history(history):

    with open(HISTORY_FILE, "w") as file:
        json.dump(history, file, indent=4)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    user_message = request.json["message"].strip().lower()

    history = load_history()

    # If waiting for order number
    if user_session["awaiting_order_number"]:

        order_number = user_message
        user_session["awaiting_order_number"] = False

        reply = f"Thanks! Your order #{order_number} is being processed. (Demo response)"

        history.append({
            "user": user_message,
            "bot": reply
        })

        save_history(history)

        return jsonify({"history": history})


    # Predefined responses
    if "track my order" in user_message or "where is my order" in user_message:

        user_session["awaiting_order_number"] = True
        reply = "Sure! Please provide your order number."

    elif "return" in user_message:

        reply = "You can return products within 7 days from 'My Orders'."

    elif "refund" in user_message:

        reply = "Refunds are processed within 5-7 business days."

    elif "delivery" in user_message:

        reply = "Standard delivery takes 3-5 business days."

    elif any(word in user_message for word in ["payment","pay","upi","credit card","debit card","card","cod","cash on delivery"]):

        reply = "Yes, you can pay using Credit Card, Debit Card, UPI, or Cash on Delivery."


    else:

        shopping_keywords = [
            "order","product","delivery","refund",
            "return","payment","pay","upi",
            "credit card","debit card","card",
            "tracking","buy","purchase"
        ]

        if not any(word in user_message for word in shopping_keywords):

            reply = "Sorry, I can only answer shopping or product-related questions."

        else:

            prompt = f"""
You are a helpful customer support chatbot for an ecommerce website.

User question:
{user_message}

Answer politely and clearly.
"""

            response = model.generate_content(prompt)

            reply = response.text


    history.append({
        "user": user_message,
        "bot": reply
    })

    save_history(history)

    return jsonify({"history": history})


@app.route("/clear", methods=["POST"])
def clear_chat():

    with open(HISTORY_FILE, "w") as file:
        json.dump([], file)

    return jsonify({"status": "cleared"})


if __name__ == "__main__":
    app.run(debug=True)