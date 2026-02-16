from src.view.prompt import prompt
from src.view.display import display

def promptHomePage():
    while True:
        s = prompt("""Home Page
    1. Review
    2. Preview
    3. Exit
...""")
        s = s.strip()
        if not s.isnumeric() or int(s) < 1 or int(s) > 3:
            display("Invalid input")
            continue
        num = int(s)
        return num