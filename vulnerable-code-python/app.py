password = "admin123"
import os
# demo change
def run(cmd):
    os.system(cmd)  # command injection

def query(user_input):
    query = "SELECT * FROM users WHERE id=" + user_input  # SQL injection
    return q
    
import os

def dangerous(user_input):
    os.system(user_input)  # command injection
#Last changes
# demo vulnerability change-23
