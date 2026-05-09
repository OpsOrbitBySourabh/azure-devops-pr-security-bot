import os

UPLOAD_FOLDER = "/uploads"

# Hardcoded Secret
SECRET_KEY = "FILE_UPLOAD_SECRET"

# Path Traversal Vulnerability
def read_file(filename):
    file_path = os.path.join(UPLOAD_FOLDER, filename)

    with open(file_path, "r") as file:
        return file.read()

# Insecure File Upload
def upload_file(filename, content):
    path = os.path.join(UPLOAD_FOLDER, filename)

    with open(path, "w") as file:
        file.write(content)

# Dangerous OS Command
def execute_backup(command):
    os.system(command)

if __name__ == "__main__":
    print(read_file("../../etc/passwd"))