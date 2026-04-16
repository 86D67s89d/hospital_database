from tui.funcs import usrman
from tui.funcs import docman
from tui.funcs import logman
from tui import login
from logger import *

def panel(usr):
    print("Добро пожаловать, администратор. Выберите функцию: ")
    print("1. Управление пользователями")
    print("2. Управление врачами")
    print("3. Журнал действий")
    print("4. Выход")

    rq = int(input("> "))
    
    match rq:
        case 1:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "UserManager")
            usrman.menu(usr)
        case 2:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "DoctorManager")
            docman.menu(usr)
        case 3:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "LogManager")
            logman.menu(usr)
        case 4:
            logger.log(usr, logstatus.LogStatus.LogoffSuccess, None)
            login.login()
        case _:
            logger.log(usr, logstatus.LogStatus.WrongCommand, (str)(rq))
            raise ValueError('Выбрана неправильная команда!')