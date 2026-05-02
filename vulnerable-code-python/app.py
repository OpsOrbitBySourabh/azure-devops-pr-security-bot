# test change
password = "admin123"
# PR test
import os

def run(cmd):
    os.system(cmd)  # command injection

def query(user_input):
    q = "SELECT * FROM users WHERE id=" + user_input  # SQL injection
    return q