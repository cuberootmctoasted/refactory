from src.model.cards import getCardsDatabase

def shrinkEmptyLinesInCards():
    with getCardsDatabase() as con:
        cursor = con.cursor()
        rows = cursor.execute("SELECT id, content FROM cards WHERE content LIKE '%\n\n%'").fetchall()
        for row in rows:
            id = row[0]
            content = str(row[1])
            newContent = content.replace("\n\n", "\n")
            cursor.execute(f"UPDATE cards SET content = ? WHERE id = ?;", (newContent, id))
        cursor.close()

if __name__ == "__main__":
    shrinkEmptyLinesInCards()