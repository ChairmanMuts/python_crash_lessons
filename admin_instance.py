from user import User
from admin import Admin, Privileges

admin1 = Admin("Andrew", "Tugume", "andrew.tugume@guardianhealth.ug")
admin1.describe_user()
admin1.privileges.show_privileges()
