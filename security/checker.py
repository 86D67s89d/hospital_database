from database.schemas import users
from argon2 import PasswordHasher
from argon2 import exceptions
import os
from security import rolechooser
from logger import *

ph = PasswordHasher()

def check(usr, pwd):
    account = users.select_certain(usr)
    if (account == None):
        print("Неправильный логин или пароль.")
        logger.log(usr, logstatus.LogStatus.LoginFail, None)
        return
    else:
        try:
            ph.verify(account[2], pwd)
        except exceptions.VerifyMismatchError:
            print("Неправильный логин или пароль.")
            logger.log(usr, logstatus.LogStatus.LoginFail, None)
        else:
            rolechooser.chooserole(account)
            logger.log(usr, logstatus.LogStatus.LoginSuccess, None)