from enum import Enum

class LogStatus(Enum):
    CreateUserSuccess = 0
    CreateUserFail = 1
    LoginSuccess = 2
    LoginFail = 3
    WrongCommand = 4
    CorrectCommand = 5
    LogoffSuccess = 6
    LogShowSuccess = 7
    LogExportSuccess = 8
    LogExportFail = 9
    UserShowSuccess = 10
    CreateSchemaSuccess = 11
    UserRemoveSuccess = 12
    UpdateUserSuccess = 13
    UpdateUserFail = 14
    DoctorShowSuccess = 15
    DoctorLinkFail = 16
    DoctorLinkSuccess = 17
    DoctorRemoveSuccess = 18
    DoctorUpdateFail = 19
    DoctorUpdateSuccess = 20
    PatientShowSuccess = 21
    PatientRemoveSuccess = 22
    PatientCreateSuccess = 23
    PatientUpdateFail = 24
    PatientUpdateSuccess = 25
    NotesShowSuccess = 26
    NoteUpdateFail = 27
    NoteUpdateSuccess = 28
    NoteCreateSuccess = 29
    NoteRemoveSuccess = 30
    ReceptionShowSuccess = 31