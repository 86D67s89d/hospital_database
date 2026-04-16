from logger import *
from tui.admin import mainpan as admin
from database.schemas import logs
import csv
from datetime import datetime
import os.path

def list(usr):
    for log in logs.select():
        print(log)
    input("Нажмите Enter чтобы продолжить...")
    logger.log(usr, logstatus.LogStatus.LogShowSuccess, None)
    menu(usr)

def export(usr):
    filepath = (str)(os.path.join('logs/' + (str)((int)(datetime.now().timestamp())) + '.csv'))
    log_list = logs.select()
    open(filepath, 'a').close()
    with open(filepath, 'w', newline='', encoding='utf-8') as file:
        try:
            writer = csv.writer(file, delimiter=';')
            writer.writerows(log_list)
        except Exception:
            logger.log(usr, logstatus.LogStatus.LogExportFail, None)
            print("Ошибка при экспортировании.")
    logger.log(usr, logstatus.LogStatus.LogExportSuccess, None)
    print("Логи были экспортированы в: " + filepath + '.')
    input("Нажмите Enter чтобы продолжить...")
    menu(usr)

def menu(usr):
    print("Журнал действий. Выберите функцию: ")
    print("1. Просмотр действий")
    print("2. Экспорт в csv")
    print("3. Выход")

    rq = int(input("> "))
    
    match rq:
        case 1:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "LogList")
            list(usr)
        case 2:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "LogExport")
            export(usr)
        case 3:
            logger.log(usr, logstatus.LogStatus.CorrectCommand, "LogManagerLeave")
            admin.panel(usr)
        case _:
            logger.log(usr, logstatus.LogStatus.WrongCommand, (str)(rq))
            raise ValueError('Выбрана неправильная команда!')