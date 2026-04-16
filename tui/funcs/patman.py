from tui.doc import mainpan as doc
from tui.recep import mainpan as recep
from logger import *
from database.schemas import patients
from datetime import datetime

def make(usr):
    rq = ""
    while (rq != 'n'):
        print("Создание нового пациента...")
        first_name = ""
        last_name = ""
        dob = ""
        gender = ""
        phone = ""
        insurance = ""
        while (first_name == ""):
            first_name = input("Введите имя пациента: ")
        while (last_name == ""):
            last_name = input("Введите фамилию пациента: ")
        while (dob == ""):
            dob = datetime.strptime(input("Введите дату рождения пациента (формат ввода: DD.MM.YYYY): "), "%d.%m.%Y").timestamp()
        while (gender == ""):
            gender = input("Введите пол пациента: ")
        while (phone == ""):
            phone = input("Введите номер телефонта пациента: ")
        while (insurance == ""):
            insurance = input("Введите номер полиса ОМС пациента: ")
        rq = input("Хотите добавить еще одного пациента? (y/n) ")
        patients.insert(first_name, last_name, dob, gender, phone, insurance)
        logger.log(usr, logstatus.LogStatus.PatientCreateSuccess, first_name + ' ' + last_name)
    print("Завершение добавления пациента(-ов)")
    menu(usr)

def change(usr):
    print("Изменение сущетсвующего пациента...")
    for patient in patients.select():
        print(patient)
    id = ""
    while id == "":
        id = input("Введите ID пациента: ")
    values = patients.select_certain(id)
    if values == None:
        print("Пациента с таким ID не существует.")
        logger.log(usr, logstatus.LogStatus.PatientUpdateFail, id)
        menu(usr)
    else:
        first_name = input("Введите новое имя пациента: ")
        if (first_name == ""):
            first_name = values[1]

        last_name = input("Введите новую фамилию пациента: ")
        if (last_name == ""):
            last_name = values[2]

        dob = input("Введите новую дату рождения пациента (формат ввода: DD.MM.YYYY): ")
        if (dob == ""):
            dob = values[3]
        else:
            dob = datetime.strptime(dob, "%d.%m.%Y").timestamp()

        gender = input("Введите новый пол пациента: ")
        if (gender == ""):
            gender = values[4]

        phone = input("Введите новый номер телефонта пациента: ")
        if (phone == ""):
            phone = values[5]

        insurance = input("Введите новый номер полиса ОМС пациента: ")
        if (insurance == ""):
            phone = values[6]

        patients.update(first_name, last_name, dob, gender, phone, insurance, id)
        logger.log(usr, logstatus.LogStatus.PatientUpdateSuccess, id)
        menu(usr)

def list(usr):
    for patient in patients.select():
        print(patient)
    input("Нажмите Enter чтобы продолжить...")
    logger.log(usr, logstatus.LogStatus.PatientShowSuccess, None)
    menu(usr)

def delete(usr):
    print("Удаление сущетсвующего пациента...")
    for patient in patients.select():
        print(patient)
    name = input("Введите ID пациента: ")
    patients.delete(name)
    logger.log(usr, logstatus.LogStatus.PatientRemoveSuccess, name)
    print("Пациент успешно удален")
    menu(usr)

def menu(usr):
    print("Управление пациентами. Выберите функцию:")
    print("1. Создать пациента")
    print("2. Просмотреть пациентов")
    print("3. Удалить пациента")
    print("4. Изменить пациента")
    print("5. Выход")
    
    rq = int(input("> "))
    
    match rq:
        case 1:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "PatientCreator")
            make(usr)
        case 2:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "PatientList")
            list(usr)
        case 3:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "PatientRemover")
            delete(usr)
        case 4:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "PatientChanger")
            change(usr)
        case 5:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "PatientManagerLeave")
            recep.panel(usr)
        case _:
            logger.log(usr, logstatus.LogStatus.WrongCommand, (str)(rq))
            raise ValueError('Выбрана неправильная команда!')