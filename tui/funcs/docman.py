from logger import *
from tui.admin import mainpan as admin
from database.schemas import doctors
from database.schemas import users

def list(usr):
    for doctor in doctors.select():
        print(doctor)
    input("Нажмите Enter чтобы продолжить...")
    logger.log(usr, logstatus.LogStatus.DoctorShowSuccess, None)
    menu(usr)

def make(usr):
    if users.select_docs() == []:
        print("Отсутствуют пользователи для привязки.")
        menu(usr)
    else:
        rq = ""
        while (rq != 'n'):
            print("Привязка врача к существующему пользователю...")
            for user in users.select_docs():
                print(user)
            name = ""
            while (name == ""):
                name = input("Введите имя пользователя для привзяки: ")
            user_id = users.select_certain(name)[0]
            first_name = ""
            last_name = ""
            speciality = ""
            phone = ""
            while (first_name == ""):
                first_name = input("Введите имя врача: ")
            while (last_name == ""):
                last_name = input("Введите фамилию врача: ")
            while (speciality == ""):
                speciality = input("Введите специальность врача: ")
            while (phone == ""):
                phone = input("Введите номер телефона врача: ")
            rq = input("Хотите привязать еще одного врача? (y/n) ")
            doctors.insert(usr, user_id, first_name, last_name, speciality, (int)(phone))
            logger.log(usr, logstatus.LogStatus.DoctorLinkSuccess, user)
            print("Завершение привязки аккаунта.")
    menu(usr)

def delete(usr):
    print("Удаление сущетсвующего врача...")
    id = input("Введите ID врача: ")
    doctors.delete(id)
    print("Врач успешно удален")
    logger.log(usr, logstatus.LogStatus.DoctorRemoveSuccess, id)
    menu(usr)

def change(usr):
    print("Изменение сущетсвующего врача...")
    for doctor in doctors.select():
        print(doctor)
    id = ""
    while id == "":
        id = input("Введите ID врача: ")
    values = doctors.select_certain(id)
    if values == None:
        print("Врача с таким ID не существует.")
        logger.log(usr, logstatus.LogStatus.DoctorUpdateFail, id)
        menu(usr)
    else:
        first_name = input("Введите новое имя врача: ")
        if (first_name == ""):
            first_name = values[2]
        last_name = input("Введите новую фамилию врача: ")
        if (last_name == ""):
            last_name = values[3]
        speciality = input("Введите новую специальность врача: ")
        if (speciality == ""):
            speciality = values[4]
        phone = input("Введите новый номер телефона врача: ")
        if (phone == ""):
            phone = values[5]
        doctors.update(id, first_name, last_name, speciality, (int)(phone))
        logger.log(usr, logstatus.LogStatus.DoctorUpdateSuccess, id)
        menu(usr)

def menu(usr):
    print("Управление врачами. Выберите функцию: ")
    print("1. Привязать врача к пользователю")
    print("2. Список врачей")
    print("3. Изменить врача")
    print("4. Удалить врача")
    print("5. Выход")

    rq = int(input("> "))
    
    match rq:
        case 1:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "DoctorCreator")
            make(usr)
        case 2:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "DoctorList")
            list(usr)
        case 3:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "DoctorChanger")
            change(usr)
        case 4:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "DoctorRemover")
            delete(usr)
        case 5:
            logger.log(usr, logstatus.LogStatus.LogoffSuccess, None)
            admin.panel(usr)
        case _:
            logger.log(usr, logstatus.LogStatus.WrongCommand, (str)(rq))
            raise ValueError('Выбрана неправильная команда!')