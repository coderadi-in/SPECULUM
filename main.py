'''Main file for the project.
Binds everything in one place.'''

# ==================================================
# SETUP
# ==================================================

# ? IMPORTS

from flask import Flask
import os

# ! SERVER INIT
server = Flask(__name__)
server.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DB_URI')
server.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
server.config['SECRET_KEY'] = os.getenv('APP_KEY')