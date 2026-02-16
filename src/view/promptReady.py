from src.view.prompt import prompt

def promptReady(s, exitCode: str):
    text = prompt(s)
    return text.strip().lower() != exitCode.strip().lower()