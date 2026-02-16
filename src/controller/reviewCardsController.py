from src.converter import getCoreFromRow, getIdFromRow, getContentFromRow, parseDateTimeToSqlDate, getFileNameFromRow
from src.view.display import display
from src.view.displayMuffled import displayMuffled
from src.view.promptReady import promptReady
from src.view.promptRefactoredContent import promptRefactoredContent
from src.view.promptRateCard import promptRateCard
from src.view.lineBreak import lineBreak
from src.view.clearScreen import clearScreen
from datetime import datetime, timezone, timedelta
from fsrs import Scheduler, Rating, Card
from src.model.cards import getCardsDatabase

def reviewCards():
    clearScreen()
    scheduler = Scheduler(desired_retention=0.85, maximum_interval=180, enable_fuzzing=True, learning_steps=(timedelta(days=1), ), relearning_steps=(timedelta(days=1), ))
    rows = []
    numReviewed = 0
    with getCardsDatabase() as con:
        cursor = con.cursor()
        rows = cursor.execute(f"SELECT * FROM cards WHERE due<='{parseDateTimeToSqlDate(datetime.now(timezone.utc))}' ORDER BY due ASC, file_name ASC, id ASC;").fetchall()
        numReviewed = cursor.execute(f"SELECT COUNT(*) FROM cards WHERE last_review='{parseDateTimeToSqlDate(datetime.now(timezone.utc))}';").fetchone()[0]
    i = numReviewed

    for row in rows:
        id = getIdFromRow(row)
        content = getContentFromRow(row)
        core = getCoreFromRow(row)
        fileName = getFileNameFromRow(row)

        clearScreen()
        display(f"({i}/{len(rows) + numReviewed})")
        display(f"[{fileName}]")
        display("")
        displayMuffled(content, 0.3)
        lineBreak()
        ready = promptReady("Press enter to reveal answer (type 'x' if you wish to discontinue)...", "x")
        if not ready:
            break

        i += 1;
        
        clearScreen()
        display(f"({i}/{len(rows) + numReviewed})")
        display(f"[{fileName}]")
        display("")
        display(content)
        display("")
        lineBreak()
        rating = promptRateCard()

        clearScreen()
        if (rating == Rating.Again):
            display(content)
            lineBreak()
            content = promptRefactoredContent()

        with getCardsDatabase() as con:
            cursor = con.cursor()

            if len(content.strip(" \n_")) == 0:
                cursor.execute("DELETE FROM cards WHERE id=?", (id, ))
                continue

            if content.strip() == "skip":
                continue

            newCore, reviewLog = scheduler.review_card(card=core, rating=rating, review_datetime=datetime.now(timezone.utc), review_duration=None)
            if newCore.due.date() == datetime.now(timezone.utc).date():
                i -= 1
            cursor.execute(f"UPDATE cards SET content = ?, file_name = ?, state = ?, step = ?, stability = ?, difficulty = ?, due = ?, last_review = ? WHERE id={id}", (parseDateTimeToSqlDate(newCore.due), content, fileName, newCore.state, newCore.stability, newCore.difficulty, newCore.due, parseDateTimeToSqlDate(newCore.last_review) if hasattr(newCore, "last_review") and newCore.last_review != None else None))
            cursor.close()

if __name__ == "__main__":
    reviewCards()