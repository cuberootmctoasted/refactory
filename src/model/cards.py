from sqlite3 import connect, Connection

DB_NAME = "school"

def getCardsDatabase() -> Connection:
    return connect(f"dbs/{DB_NAME}.db")

hasInit = False
if not hasInit:
    hasInit = True
    with getCardsDatabase() as con:
        cur = con.cursor()
        cur.execute(f"CREATE TABLE IF NOT EXISTS cards (id INTEGER PRIMARY KEY AUTOINCREMENT, content TEXT NOT NULL, file_name TEXT NOT NULL, state TINYINT NOT NULL, step INTEGER, stability REAL, difficulty REAL, due DATE, last_review DATE)")
        cur.close()

