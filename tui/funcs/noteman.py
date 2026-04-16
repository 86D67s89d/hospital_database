from logger import *
from tui.doc import mainpan as doc
from database.schemas import notes
from database.schemas import doctors
from database.schemas import patients
from datetime import datetime

def list(usr):
    for note in notes.select():
        print(note)
    input("Нажмите Enter чтобы продолжить...")
    logger.log(usr, logstatus.LogStatus.NotesShowSuccess, None)
    menu(usr)

def make(usr):
    print("Создание новой записки...")
    for patient in patients.select():
            print(patient)
    patient_id = ""
    while (patients.select_certain(patient_id) == None):
        print("Пациент с данным ID отсутствует.")
        patient_id = input("Введите ID пациента: ")
    text = input("Введите содержание записки: ")
    notes.insert(doctors.select_certain(usr)[0], patient_id, (int)(datetime.now().timestamp()), text)
    print("Завершение создания записки.")
    logger.log(usr, logstatus.LogStatus.NoteCreateSuccess, None)
    menu(usr)

def change(usr):
    print("Изменение сущетсвующей записки...")
    for note in notes.select():
        print(note)
    id = ""
    while id == "":
        id = input("Введите ID записки: ")
    values = notes.select_certain(id)
    if values == None:
        print("Записки с таким ID не существует.")
        logger.log(usr, logstatus.LogStatus.NoteUpdateFail, id)
        menu(usr)
    if values[2] != doctors.select_certain(usr)[0]:
        print("Вы не имеете права менять записку данного врача.")
        logger.log(usr, logstatus.LogStatus.NoteUpdateFail, id)
        menu(usr)
    else:
        for patient in patients.select():
            print(patient)

        patient_id = input("Введите новый ID пациента: ")
        if (patients.select_certain(patient_id) == None):
            patient_id = values[1]

        text = input("Введите новое содержание записки: ")
        if (text == ""):
            text = values[4]

        notes.update(patient_id, text)
        logger.log(usr, logstatus.LogStatus.NoteUpdateSuccess, id)
        menu(usr)

def delete(usr):
    print("Удаление сущетсвующей записки...")
    id = input("Введите ID записки: ")
    notes.delete(id)
    print("Записка успешно удалена")
    logger.log(usr, logstatus.LogStatus.NoteRemoveSuccess, id)
    menu(usr)

def menu(usr):
    print("Управление пациентами. Выберите функцию:")
    print("1. Создать записку")
    print("2. Просмотреть записки")
    print("3. Удалить записку")
    print("4. Изменить записку")
    print("5. Выход")
    
    rq = int(input("> "))
    
    match rq:
        case 1:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "NoteCreator")
            make(usr)
        case 2:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "NoteList")
            list(usr)
        case 3:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "NoteRemover")
            delete(usr)
        case 4:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "NoteChanger")
            change(usr)
        case 5:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "NoteManagerLeave")
            doc.panel(usr)
        case _:
            logger.log(usr, logstatus.LogStatus.WrongCommand, (str)(rq))
            raise ValueError('Выбрана неправильная команда!')