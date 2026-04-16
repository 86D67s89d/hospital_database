from security import checker

def login():
    print("Добро пожаловать в больницу.")
    usr = input("Введите логин: ")
    pwd = input("Введите пароль: ")
    
    checker.check(usr, pwd)