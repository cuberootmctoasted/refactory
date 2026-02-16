from src.model.cards import getCardsDatabase
from src.view.clearScreen import clearScreen
from src.view.display import display
from src.view.lineBreak import lineBreak
from src.view.promptReady import promptReady
import datetime
from src.converter import parseDateTimeToSqlDate

def previewCards():
    clearScreen()
    with getCardsDatabase() as con:
        cursor = con.cursor()
        today = datetime.datetime.now(datetime.timezone.utc)

        display("Cards Reviewed")
        for daysDelta in range(-7, 1):
            day = today + datetime.timedelta(days=daysDelta)
            cardsDoneThatDay = cursor.execute(f"SELECT COUNT(*) FROM cards WHERE last_review='{parseDateTimeToSqlDate(day)}'").fetchone()[0]
            display(f"{parseDateTimeToSqlDate(day)}: {cardsDoneThatDay if cardsDoneThatDay > 0 else ''}")

        lineBreak()

        display("Cards to Review")
        for daysDelta in range(0, 8):
            day = today + datetime.timedelta(days=daysDelta)
            cardsToReviewThatDay = cursor.execute(f"SELECT COUNT(*) FROM cards WHERE due{'<=' if daysDelta == 0 else '='}'{parseDateTimeToSqlDate(day)}'").fetchone()[0]
            display(f"{parseDateTimeToSqlDate(day)}: {cardsToReviewThatDay if cardsToReviewThatDay > 0 else ''}")

        cursor.close()
    promptReady("...", "")