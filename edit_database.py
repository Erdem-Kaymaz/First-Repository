import sqlite3
from werkzeug.security import generate_password_hash
connection = sqlite3.connect('SQlite.db', check_same_thread=False)
cursor = connection.cursor()

connection.commit()
connection.close()
