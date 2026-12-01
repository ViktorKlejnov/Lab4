class User:
    def __init__(self, name):
        self.name = name

    def login(self):
        print(f"{self.name} вошёл в систему")

class Admin(User):
    def ban(self, username):
        print(f"Админ {self.name} заблокировал {username}")

admin = Admin("User")
admin.login()
admin.ban("user123")