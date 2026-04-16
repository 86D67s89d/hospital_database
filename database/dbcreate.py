import sqlite3
from logger import *

def create_db(db_name):
    print("Создание базы данных...")
    connection = sqlite3.connect(db_name)
    connection.close()