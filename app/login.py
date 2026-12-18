
username = "admin"
password = "python123"

attempts = 0

print("Welcome to the Login System")

while attempts < 3:

    user = input("Enter username: ")
    user_password = input("Enter password: ")

    if user == username and user_password == password:
        print("Login successful!")
        break

    else:
        attempts += 1
        print("Incorrect credentials.")
        print("Attempts remaining:", 3 - attempts)

if attempts == 3:
    print("Maximum attempts reached.")
