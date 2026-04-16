import os
from tui import login
from tui.admin import admin_init
from dotenv import load_dotenv
from database import dbcreate
from database import schcreate
from logger import *

load_dotenv()

if(os.path.exists(os.environ['DB_NAME']) == False):
    print("Отсутствует база данных.")
    dbcreate.create_db(os.environ['DB_NAME'])

if(os.stat(os.environ['DB_NAME']).st_size == 0):
    schcreate.create_schemas(os.environ['DB_NAME'])
    print("Отсутствует аккаунт администратора.")
    admin_init.admin_init()
    login.login()
else:
    login.login()