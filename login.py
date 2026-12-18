
def check_login(username, password):

    correct_username = "admin"
    correct_password = "python123"

    if username == correct_username and password == correct_password:
        return True
    else:
        return False


if __name__ == "__main__":

    print("Welcome to the Login System")

    user = input("Enter username: ")
    user_password = input("Enter password: ")

    if check_login(user, user_password):
        print("Login successful!")
    else:
        print("Incorrect username or password.")
