from tui.recep import mainpan as recep
from tui.doc import mainpan as doc
from database.schemas import receptions
from database.schemas import patients
from database.schemas import doctors
from logger import *
from datetime import datetime
from statuses import statuses

def list(usr, isDoc):
    for reception in receptions.select():
        print(reception)
    input("Нажмите Enter чтобы продолжить...")
    logger.log(usr, logstatus.LogStatus.ReceptionShowSuccess, None)
    match isDoc:
        case True:
            doc_menu(usr)
        case False:
            rec_menu(usr)

def change(usr, isDoc):
    print("Изменение сущетсвующей записи...")
    for reception in receptions.select():
        print(reception)
    id = ""
    while id == "":
        id = input("Введите ID записи: ")
    values = receptions.select_certain(id)
    if values == None:
        print("Записи с таким ID не существует.")
        logger.log(usr, logstatus.LogStatus.ReceptionUpdateFail, id)
        match isDoc:
            case True:
                doc_menu(usr)
            case False:
                rec_menu(usr)
    else:
        match isDoc:
            case True:
                status = input("Введите статус приема (pending, accepted, done): ")
                match status:
                    case "pending":
                        status = statuses.Status.Pending
                    case "accepted":
                        status = statuses.Status.Accepted
                    case "done":
                        status = statuses.Status.Done
            case False:
                for patient in patients.select():
                    print(patient)
                patient_id = input("Введите ID пациента: ")
                if (patients.select_certain(patient_id) == None):
                    patient_id = values[1]
                purpose = input("Введите причину приема: ")
                if (purpose == ""):
                    purpose = values[4]
    match isDoc:
        case True:
            receptions.doc_update(id, doctors.select_certain(usr)[0], status)
        case False:
            receptions.rec_update(id, patient_id, (int)(datetime.now().timestamp()), purpose)

def make(usr):
    print("Создание новой записи...")
    for patient in patients.select():
        print(patient)
    patient_id = ""
    while (patients.select_certain(patient_id) == None):
        print("Пациент с данным ID отсутствует.")
        patient_id = input("Введите ID пациента: ")
    purpose = ""
    while (purpose == ""):
        purpose = input("Введите причину приема: ")
    receptions.insert(patient_id, (int)(datetime.now().timestamp()), purpose, statuses.Status.Pending)
    print("Завершение создания записки.")
    logger.log(usr, logstatus.LogStatus.ReceptionCreateSuccess, None)
    rec_menu(usr)

def delete(usr):
    raise NotImplementedError

def rec_menu(usr):
    print("Управление записями. Выберите функцию:")
    print("1. Создать запись")
    print("2. Просмотреть записи")
    print("3. Удалить запись")
    print("4. Изменить запись")
    print("5. Выход")
    
    rq = int(input("> "))
    
    match rq:
        case 1:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "ReceptionCreator")
            make(usr)
        case 2:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "ReceptionList")
            list(usr, False)
        case 3:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "ReceptionRemover")
            delete(usr)
        case 4:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "ReceptionChanger")
            change(usr, False)
        case 5:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "ReceptionManagerLeave")
            recep.panel(usr)
        case _:
            logger.log(usr, logstatus.LogStatus.WrongCommand, (str)(rq))
            raise ValueError('Выбрана неправильная команда!')
def doc_menu(usr):
    print("Управление записями. Выберите функцию:")
    print("1. Просмотреть записи")
    print("2. Изменить запись")
    print("3. Выход")
    
    rq = int(input("> "))
    
    match rq:
        case 1:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "RecordList")
            list(usr, True)
        case 2:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "RecordChanger")
            change(usr, True)
        case 3:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "RecordManagerLeave")
            doc.panel(usr)
        case _:
            logger.log(usr, logstatus.LogStatus.WrongCommand, (str)(rq))
            raise ValueError('Выбрана неправильная команда!')