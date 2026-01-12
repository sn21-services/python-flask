import os

class Config:
    SECRET_KEY = os.getenv('FLASK_ENV')
