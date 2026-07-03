import os

def verify(result):

    if not result["success"]:
        return False

    return os.path.exists(result["project"])