from flask import Flask
from routes.expense_routes import expense_bp
from routes.chatbot_routes import chat_bp

app = Flask(__name__)
app.register_blueprint(expense_bp)
app.register_blueprint(chat_bp)

if __name__ == "__main__":
    app.run(debug=True)
