from flask import Blueprint, request, jsonify
from database import get_connection
from ai_chat import get_ai_response

chat_bp = Blueprint("chat", __name__)

@chat_bp.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message")

    ai_reply = get_ai_response(user_message)

    # Save to SQL Server
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO ChatHistory (message, reply) VALUES (?, ?)",
        user_message, ai_reply
    )
    conn.commit()
    conn.close()

    return jsonify({
        "reply": ai_reply
    })
