from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

db = SQLAlchemy(app)
CORS(app)

@app.route("/")
def home():
    return jsonify({"message": "MindScan AI Running on Vercel 🚀"})

@app.route("/test")
def test():
    return jsonify({"status": "success"})

# Vercel handler
def handler(request):
    return app(request.environ, start_response=lambda *args: None)
