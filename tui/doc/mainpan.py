from tui import login
from tui.funcs import patman
from tui.funcs import recman
from tui.funcs import noteman
from logger import *

def panel(usr):
    print("Добро пожаловать, врач. Выберите функцию: ")
    print("1. Управление записями")
    print("2. Просмотр пациентов")
    print("3. Управление заметками")
    print("4. Выход")
    
    rq = int(input("> "))
    
    match rq:
        case 1:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "RecordManager")
            recman.doc_menu(usr)
        case 2:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "PatientList")
            patman.list(usr)
        case 3:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "NoteManager")
            noteman.menu(usr)
        case 4:
            logger.log(usr, logstatus.LogStatus.LogoffSuccess, None)
            login.login()
        case _:
            logger.log(usr, logstatus.LogStatus.WrongCommand, (str)(rq))
            raise ValueError('Выбрана неправильная команда!')