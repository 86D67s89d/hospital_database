import sqlite3
import os
from logger import *

def create(db_name):
    connection = sqlite3.connect(db_name)
    cursor = connection.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Doctors (
        id INTEGER PRIMARY KEY,
        user_id INTEGER NOT NULL UNIQUE,
        first_name TEXT NOT NULL,
        last_name TEXT NOT NULL,
        speciality TEXT NOT NULL,
        phone INT NOT NULL,
        FOREIGN KEY(user_id) REFERENCES Users(id)
    )
    ''')

    connection.commit()
    connection.close()

def select():
    connection = sqlite3.connect(os.environ['DB_NAME'])
    cursor = connection.cursor()

    cursor.execute('SELECT * FROM Doctors')
    logs = cursor.fetchall()

    connection.close()
    return logs

def insert(usr, user, first_name, last_name, speciality, phone):
    connection = sqlite3.connect(os.environ['DB_NAME'])
    cursor = connection.cursor()
    try:
        cursor.execute('INSERT INTO Doctors (user_id, first_name, last_name, speciality, phone) VALUES (?, ?, ?, ?, ?)', (user, first_name, last_name, speciality, phone))
    except sqlite3.IntegrityError:
        print("Данный пользователь уже привязан к врачу.")
        logger.log(usr, logstatus.LogStatus.DoctorLinkFail, user)
    connection.commit()
    connection.close()

def delete(id):
    connection = sqlite3.connect(os.environ['DB_NAME'])
    cursor = connection.cursor()

    cursor.execute('DELETE FROM Doctors WHERE id = ?', (id,))

    connection.commit()
    connection.close()

def select_certain(id):
    connection = sqlite3.connect(os.environ['DB_NAME'])
    cursor = connection.cursor()

    cursor.execute('SELECT * FROM Doctors WHERE id = ?', (id,))
    certain_user = cursor.fetchone()
    
    connection.close()
    return(certain_user)

def update(id, first_name, last_name, speciality, phone):
    connection = sqlite3.connect(os.environ['DB_NAME'])
    cursor = connection.cursor()

    cursor.execute('UPDATE Doctors SET first_name = ?, last_name = ?, speciality = ?, phone = ? WHERE id = ?', (first_name, last_name, speciality, phone, id))

    connection.commit()
    connection.close()