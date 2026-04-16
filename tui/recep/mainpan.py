from tui import login
from tui.funcs import patman
from tui.funcs import recman
from logger import *

def panel(usr):
    print("Добро пожаловать, регистратор. Выберите функцию: ")
    print("1. Управление пациентами")
    print("2. Управление записями")
    print("3. Выход")
    
    rq = int(input("> "))
    
    match rq:
        case 1:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "PatientManager")
            patman.menu(usr)
        case 2:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "RecordManager")
            recman.rec_menu(usr)
        case 3:
            logger.log(usr, logstatus.LogStatus.LogoffSuccess, None)
            login.login()
        case _:
            logger.log(usr, logstatus.LogStatus.WrongCommand, (str)(rq))
            raise ValueError('Выбрана неправильная команда!')