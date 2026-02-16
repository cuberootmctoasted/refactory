from src.controller.homePageController import homePage
from src.controller.actions.convertNotesToCards import convertNotesToCards
from src.controller.actions.deleteContentlessCards import deleteContentlessCards
from src.controller.actions.shrinkEmptyLinesInCards import shrinkEmptyLinesInCards

if __name__ == "__main__":
    convertNotesToCards()
    shrinkEmptyLinesInCards()
    deleteContentlessCards()
    while (True):
        homePage()