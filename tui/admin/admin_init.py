from database import usrcreate
from roles import roles

def admin_init():
    print("Создание аккаунта администратора...")
    name = input("Введите логин: ")
    pwd = input("Введите пароль: ")
    usrcreate.create_user("SYSTEM", name, pwd, roles.Role.Administrator)