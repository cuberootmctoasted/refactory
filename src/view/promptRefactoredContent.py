from src.view.prompt import prompt
from src.view.display import display

def promptRefactoredContent():
    content = ""
    display("Type ';;' to finish refactoring.")
    display("Refactored Content:")
    while True:
        line = prompt("")
        if line.strip() == ";;":
            break
        content += line + "\n"
    content = content.strip()
    return content
        