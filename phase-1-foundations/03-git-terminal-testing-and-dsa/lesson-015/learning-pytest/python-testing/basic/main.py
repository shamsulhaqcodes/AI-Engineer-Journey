def get_weather(temp):
    if temp > 20:
        return "Hot"
    return "Cold"


def add(a, b):
    return a+b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Can't divided by 0")
    return a/b

class UseManager:
    def __init__(self):
        self.users = {}

    def add_user(self, username, email):
        if username in self.users:
            raise ValueError("Username already exists")
        self.add_user[username] = email
        return True

    def get_user(self, username):
        return self.users.get(username)
