from roles import roles
from tui.admin import mainpan as admin
from tui.doc import mainpan as doc
from tui.recep import mainpan as recep

def chooserole(acc):
    role = acc[3]

    match role:
        case roles.Role.Administrator:
            admin.panel(acc[1])
        case roles.Role.Doctor:
            doc.panel(acc[1])
        case roles.Role.Receptionist:
            recep.panel(acc[1])