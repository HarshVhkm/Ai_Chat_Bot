from flask import Flask
from flask_cors import CORS
from routes.chat import chat_bp
from routes.tasks import tasks_bp

app = Flask(__name__)

# ✅ ENABLE CORS FOR ALL ROUTES
CORS(app, resources={r"/*": {"origins": "*"}})

app.register_blueprint(chat_bp)
app.register_blueprint(tasks_bp)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
