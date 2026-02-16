from src.view.clearScreen import clearScreen
from src.view.promptHomePage import promptHomePage
from src.controller.reviewCardsController import reviewCards
from src.controller.previewCardsController import previewCards
import sys

def homePage():
    clearScreen()
    option = promptHomePage()
    if option == 1:
        reviewCards()
    elif option == 2:
        previewCards()
    elif option == 3:
        sys.exit(0)