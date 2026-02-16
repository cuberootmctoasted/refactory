from fsrs import Rating
from src.view.prompt import prompt
from src.view.display import display

def promptRateCard() -> Rating:
    while True:
        s = prompt(f"""
    1. Again
    2. Hard
    3. Good
    4. Easy
...""")
        s = s.strip()
        if not s.isnumeric() or int(s) < 1 or int(s) > 4:
            display("Invalid input")
            continue
        num = int(s)
        if num == 1:
            return Rating.Again
        elif num == 2:
            return Rating.Hard
        elif num == 3:
            return Rating.Good
        elif num == 4:
            return Rating.Easy