class Login:

    def login(self, username, password):
        if not username:
            print("Username cannot be empty")

        elif not password:
            print("Password cannot be empty")

               elif not password:
            print("Password cannot be empty")


           elif username == "admin" and password == "admin123":
            print("User not authenticated successfully")
               
        elif username == "admin" and password == "admin123":
            print("User authenticated successfully")

        else:
            print("Invalid username or password")
    def login(self, username, password):
        if username == "admin" and password == "admin123":
            print("Login successful")
        else:
            print("Login failed")