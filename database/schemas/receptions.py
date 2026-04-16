import sqlite3
import os
from statuses import statuses

def create(db_name):
    connection = sqlite3.connect(db_name)
    cursor = connection.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Receptions (
        id INTEGER PRIMARY KEY,
        patient_id INTEGER NOT NULL,
        doctor_id INTEGER NOT NULL,
        timestamp INT NOT NULL,
        purpose TEXT NOT NULL,
        status TEXT NOT NULL,
        FOREIGN KEY(patient_id) REFERENCES Patients(id)
        FOREIGN KEY(doctor_id) REFERENCES Doctors(id)
    )
    ''')

    connection.commit()
    connection.close()

def insert(patient_id, timestamp, purpose, status):
    connection = sqlite3.connect(os.environ['DB_NAME'])
    cursor = connection.cursor()

    cursor.execute('INSERT INTO Receptions (patient_id, timestamp, purpose, status) VALUES (?, ?, ?, ?)', (patient_id, timestamp, purpose, status))

    connection.commit()
    connection.close()

def select_certain(id):
    connection = sqlite3.connect(os.environ['DB_NAME'])
    cursor = connection.cursor()

    cursor.execute('SELECT * FROM Receptions WHERE (id = "' + id + '")')
    certain_user = cursor.fetchone()

    connection.close()
    return(certain_user)

def select():
    connection = sqlite3.connect(os.environ['DB_NAME'])
    cursor = connection.cursor()

    cursor.execute('SELECT * FROM Receptions')
    patients = cursor.fetchall()

    connection.close()
    return patients

def delete(id):
    connection = sqlite3.connect(os.environ['DB_NAME'])
    cursor = connection.cursor()

    cursor.execute('DELETE FROM Receptions WHERE id = ?', (id,))

    connection.commit()
    connection.close()

def doc_update(id, doc_id, status):
    connection = sqlite3.connect(os.environ['DB_NAME'])
    cursor = connection.cursor()

    cursor.execute('UPDATE Receptions SET doc_id = ?, status = ? WHERE id = ?', (doc_id, status, id))

    connection.commit()
    connection.close()

def rec_update(id, patient_id, timestamp, purpose):
    connection = sqlite3.connect(os.environ['DB_NAME'])
    cursor = connection.cursor()

    cursor.execute('UPDATE Receptions SET patient_id = ?, timestamp = ?, purpose = ?, status = ? WHERE id = ?', (patient_id, timestamp, purpose, (int)(statuses.Status.Blank), id))

    connection.commit()
    connection.close()