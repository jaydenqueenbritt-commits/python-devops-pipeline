
from login import check_login

def test_correct_login():
    assert check_login("admin", "python123") == True

def test_incorrect_password():
    assert check_login("admin", "wrong") == False

def test_incorrect_username():
    assert check_login("user", "python123") == False
