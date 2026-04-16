from argon2 import PasswordHasher
from database.schemas import users
import sqlite3
from logger import *
def update_user(user, oldname, name, pwd, role):
    ph = PasswordHasher()
    try:
        users.update(oldname, name, ph.hash(pwd), (int)(role))
    except sqlite3.IntegrityError:
        logger.log(user, logstatus.LogStatus.UpdateUserFail, name)
        return
    else:
        print("Аккаунт успешно создан.")
        logger.log(user, logstatus.LogStatus.UpdateUserSuccess, name)