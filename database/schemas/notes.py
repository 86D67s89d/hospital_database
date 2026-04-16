import sqlite3
import os

def create(db_name):
    connection = sqlite3.connect(db_name)
    cursor = connection.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Notes (
        id INTEGER PRIMARY KEY,
        patient_id INTEGER NOT NULL,
        author_id INTEGER NOT NULL,
        timestamp INT NOT NULL,
        text TEXT NOT NULL,
        FOREIGN KEY(patient_id) REFERENCES Patients(id)
        FOREIGN KEY(author_id) REFERENCES Users(id)
    )
    ''')

    connection.commit()
    connection.close()

def insert(author_id, patient_id, timestamp, text):
    connection = sqlite3.connect(os.environ['DB_NAME'])
    cursor = connection.cursor()

    cursor.execute('INSERT INTO Notes (patient_id, author_id, timestamp, text) VALUES (?, ?, ?, ?)', (patient_id, author_id, timestamp, text))

    connection.commit()
    connection.close()

def select_certain(id):
    connection = sqlite3.connect(os.environ['DB_NAME'])
    cursor = connection.cursor()

    cursor.execute('SELECT * FROM Notes WHERE (id = "' + id + '")')
    certain_user = cursor.fetchone()

    connection.close()
    return(certain_user)

def select():
    connection = sqlite3.connect(os.environ['DB_NAME'])
    cursor = connection.cursor()

    cursor.execute('SELECT * FROM Notes')
    patients = cursor.fetchall()

    connection.close()
    return patients

def delete(id):
    connection = sqlite3.connect(os.environ['DB_NAME'])
    cursor = connection.cursor()

    cursor.execute('DELETE FROM Notes WHERE id = ?', (id,))

    connection.commit()
    connection.close()

def update(id, patient_id, text):
    connection = sqlite3.connect(os.environ['DB_NAME'])
    cursor = connection.cursor()

    cursor.execute('UPDATE Notes SET patient_id = ?, text = ? WHERE id = ?', (patient_id, text, id))

    connection.commit()
    connection.close()