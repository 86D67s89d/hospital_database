from tui.admin import mainpan as admin
from logger import *
from database.schemas import users
from database import usrcreate
from database import usrupdate
from roles import roles

def list(usr):
    for user in users.select():
        print(user)
    input("Нажмите Enter чтобы продолжить...")
    logger.log(usr, logstatus.LogStatus.UserShowSuccess, None)
    menu(usr)

def make(usr):
    rq = ""
    while (rq != 'n'):
        print("Создание нового аккаунта...")
        role = input("Введите роль (doctor, receptionist)): ")
        name = ""
        pwd = ""
        match role:
            case "doctor":
                rolenum = roles.Role.Doctor
            case "receptionist":
                rolenum = roles.Role.Receptionist
            case _:
                raise ValueError('Введена неправильная роль!')
        while (name == ""):
            name = input("Введите лоигн: ")
        while (pwd == ""):
            pwd = input("Введите пароль (Реккомендуется иметь сложный пароль, для предотвращения взломов): ")
        rq = input("Хотите добавить еще одного пользователя? (y/n) ")
        usrcreate.create_user(usr, name, pwd, rolenum)
    print("Завершение добавления аккаунта(-ов)")
    menu(usr)

def delete(usr):
    print("Удаление сущетсвующего аккаунта...")
    name = input("Введите лоигн аккаунта: ")
    users.delete(name)
    logger.log(usr, logstatus.LogStatus.UserRemoveSuccess, name)
    print("Аккаунт успешно удален")
    menu(usr)

def change(usr):
    print("Изменение сущетсвующего аккаунта...")
    name = input("Введите лоигн аккаунта: ")
    values = users.select_certain(name)
    if values == None:
        print("Аккаунта с таким именем не существует.")
        menu(usr)
    elif values[0] != 1:
        new_role = input("Введите новую роль (doctor, receptionist)): ")
        match new_role:
            case "doctor":
                new_role = roles.Role.Doctor
            case "receptionist":
                new_role = roles.Role.Receptionist
            case "":
                new_role = values[3]
            case _:
                raise ValueError('Введена неправильная роль!')
        new_name = input("Введите новый лоигн: ")
        if new_name == "":
            new_name = values[1]
        new_pwd = input("Введите новый пароль (Реккомендуется иметь сложный пароль, для предотвращения взломов): ")
        if new_pwd == "":
            new_name = values[2]
        usrupdate.update_user(usr, name, new_name, new_pwd, new_role)
        menu(usr)
    else:
        new_role = values[3]
        new_name = input("Введите новый лоигн: ")
        if new_name == "":
            new_name = values[1]
        new_pwd = input("Введите новый пароль (Реккомендуется иметь сложный пароль, для предотвращения взломов): ")
        if new_pwd == "":
            new_name = values[2]
        usrupdate.update_user(usr, name, new_name, new_pwd, new_role)
        menu(usr)

def menu(usr):
    print("Управление пользователями. Выберите функцию: ")
    print("1. Список пользователей")
    print("2. Создание пользователя")
    print("3. Изменить пользователя")
    print("4. Удалить пользователя")
    print("5. Выход")

    rq = int(input("> "))
    
    match rq:
        case 1:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "UserList")
            list(usr)
        case 2:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "UserCreator")
            make(usr)
        case 3:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "UserChanger")
            change(usr)
        case 4:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "UserRemover")
            delete(usr)
        case 5:
            logger.log(usr, logstatus.LogStatus.LogoffSuccess, None)
            admin.panel(usr)
        case _:
            logger.log(usr, logstatus.LogStatus.WrongCommand, (str)(rq))
            raise ValueError('Выбрана неправильная команда!')