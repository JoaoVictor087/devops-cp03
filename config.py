import os

SQLALCHEMY_DATABASE_URI = os.environ.get('DB_URI') or "mysql+pymysql://root:root@localhost:3306/dimdim_db"

DEBUG = os.environ.get('FLASK_ENV') != 'production'
SECRET_KEY = os.environ.get('SECRET_KEY') or 'secret-key-jwt'
SQLALCHEMY_TRACK_MODIFICATIONS = False