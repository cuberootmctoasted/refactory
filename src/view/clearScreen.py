import sys
import os
import platform

def clearScreen():
    try:
        if platform.system() == "Windows":
            os.system('cls')
        else:
            os.system('clear')
    except Exception as e:
        pass
    try:
        sys.stdout.write("\033[2J\033[H")
        sys.stdout.flush()
    except Exception as e:
        pass
    try:
        sys.stdout.write("\033[3J\033[H")
        sys.stdout.flush()
    except Exception as e:
        pass