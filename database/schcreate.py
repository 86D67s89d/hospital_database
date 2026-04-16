from database.schemas import *
from logger import *

def create_schemas(db_name):
    print("Создание таблиц...")
    users.create(db_name)
    doctors.create(db_name)
    patients.create(db_name)
    receptions.create(db_name)
    notes.create(db_name)
    logs.create(db_name)

    logger.log("SYSTEM", logstatus.LogStatus.CreateSchemaSuccess, "Users")
    logger.log("SYSTEM", logstatus.LogStatus.CreateSchemaSuccess, "Doctors")
    logger.log("SYSTEM", logstatus.LogStatus.CreateSchemaSuccess, "Patients")
    logger.log("SYSTEM", logstatus.LogStatus.CreateSchemaSuccess, "Receptions")
    logger.log("SYSTEM", logstatus.LogStatus.CreateSchemaSuccess, "Notes")
    logger.log("SYSTEM", logstatus.LogStatus.CreateSchemaSuccess, "Logs")