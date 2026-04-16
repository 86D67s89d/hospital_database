from database.schemas import logs
from datetime import datetime

def log(user, status, details):
    logs.insert(user, (str)(status), (int)(datetime.now().timestamp()), details)