from datetime import datetime, timezone
from fsrs import Card

def parseSqlDateToDateTime(s):
    return datetime.strptime(s, "%Y-%m-%d").replace(tzinfo=timezone.utc) if s != None else None

def parseDateTimeToSqlDate(date: datetime):
    return str(date.date())

def getCoreFromRow(row):
    return Card(state=row[3], step=row[4], stability=row[5], difficulty=row[6], due=parseSqlDateToDateTime(row[7]), last_review=row[8])

def getIdFromRow(row):
    return row[0]

def getFileNameFromRow(row):
    return row[2]

def getContentFromRow(row):
    return row[1]

def coreToString(core: Card):
    return f"""state={core.state}, step={core.step}, stability={core.stability}, difficulty={core.difficulty}, due={core.due if hasattr(core, "due") else None}, last_review={core.last_review if hasattr(core, "last_review") else None}"""