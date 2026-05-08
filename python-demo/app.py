import os
import sqlite3

# Command Injection Vulnerability
def run_command(user_input):
    os.system(user_input)

# SQL Injection Vulnerability
def login(user_id):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    query = "SELECT * FROM users WHERE id = " + user_id
    cursor.execute(query)

    return cursor.fetchall()

# Hardcoded Secret
API_KEY = "admin123"

# Weak Password Check
def check_password(password):
    if password == "password123":
        return True

    return False

# Dangerous eval() usage
def calculate(expression):
    return eval(expression)


if __name__ == "__main__":
    run_command("ls")
    print(login("1"))