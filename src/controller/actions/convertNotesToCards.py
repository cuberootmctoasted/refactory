from src.model.cards import getCardsDatabase
from src.model.notes import cleanNotes, getContentsNotes
from src.converter import parseDateTimeToSqlDate
from fsrs import Card

def convertNotesToCards():
    dict = getContentsNotes()
    with getCardsDatabase() as con:
        cursor = con.cursor()
        for fileName in dict:
            for content in dict[fileName]:
                core = Card()
                cursor.execute("""INSERT INTO cards 
                                    (content, file_name, state, step, stability, difficulty, due, last_review)
                                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                                    (content.strip(), fileName, core.state, core.step, core.stability, core.difficulty, parseDateTimeToSqlDate(core.due) if hasattr(core, "due") and core.due != None else None, parseDateTimeToSqlDate(core.last_review) if hasattr(core, "last_review") and core.last_review != None else None)
                )
        cursor.close()
    cleanNotes()

if __name__ == "__main__":
    convertNotesToCards()