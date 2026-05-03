password = "admin123"
import os
# demo change
def run(cmd):
    os.system(cmd)  # command injection

def query(user_input):
    q = "SELECT * FROM users WHERE id=" + user_input  # SQL injection
    return q

#Last changes
# demo vulnerability change
# demo vulnerability change-23