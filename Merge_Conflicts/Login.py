class Login:

    def login(self, username, password):
        if username == "admin" and password == "admin123":
            print("Login successful")
        else:
            print("Login failed")