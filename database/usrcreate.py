from argon2 import PasswordHasher
from database.schemas import users
import sqlite3
from logger import *
def create_user(user, name, pwd, role):
    ph = PasswordHasher()
    try:
        users.insert(name, ph.hash(pwd), (int)(role))
    except sqlite3.IntegrityError:
        print("Аккаунт с данным инменем пользователя уже существует. Попробуйте еще раз.")
        logger.log(user, logstatus.LogStatus.CreateUserFail, name)
        return
    else:
        print("Аккаунт успешно создан.")
        logger.log(user, logstatus.LogStatus.CreateUserSuccess, name)