# ❌ Hardcoded secret
DB_PASSWORD = "admin123"

import os
import sqlite3

def get_user(user_input):
    conn = sqlite3.connect("test.db")
    cursor = conn.cursor()

    # ❌ SQL Injection vulnerability
    query = "SELECT * FROM users WHERE id = " + user_input
    cursor.execute(query)

    return cursor.fetchall()


def run_command(cmd):
    # ❌ Command Injection
    os.system(cmd)


def insecure_eval(data):
    # ❌ Dangerous eval usage
    return eval(data)


def weak_hash(password):
    import hashlib
    # ❌ Weak hashing (MD5)
    return hashlib.md5(password.encode()).hexdigest()


def file_access(filename):
    # ❌ Path traversal vulnerability
    with open("/tmp/" + filename, "r") as f:
        return f.read()


if __name__ == "__main__":
    user_id = input("Enter user id: ")
    print(get_user(user_id))