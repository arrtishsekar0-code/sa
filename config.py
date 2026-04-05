import os

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "mindscan_secret")

    # In-memory DB for Vercel
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"

    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JSON_SORT_KEYS = False
