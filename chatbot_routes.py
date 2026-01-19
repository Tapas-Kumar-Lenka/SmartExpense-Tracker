from flask import Blueprint, request, render_template, jsonify
from services.rag_chat_service import get_rag_response

chat_bp = Blueprint("chat_bp", __name__)

@chat_bp.route("/chat", methods=["GET"])
def chat_ui():
    return render_template("chatbot.html")

@chat_bp.route("/chat_api", methods=["POST"])
def chat_api():
    user_msg = request.json.get("message", "")
    reply = get_rag_response(user_msg)
    return jsonify({"reply": reply})
