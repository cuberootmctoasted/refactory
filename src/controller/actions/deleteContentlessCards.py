from src.model.cards import getCardsDatabase

def deleteContentlessCards():
    with getCardsDatabase() as con:
        cursor = con.cursor()
        rows = cursor.execute("SELECT id, content FROM cards WHERE content LIKE '%_%'").fetchall()
        idsToDelete = []
        for row in rows:
            id = row[0]
            content: str = row[1]
            if len(content.strip(" \n_")) == 0:
                idsToDelete.append((id, ))
        cursor.executemany("DELETE FROM cards WHERE id=?", idsToDelete)
        cursor.close()