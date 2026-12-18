"""Keep fictional planning scenarios independent of archived schedules."""
import re
from datetime import datetime
from zoneinfo import ZoneInfo

TERM = re.compile(r"\b(?:(?:spring|summer|fall|autumn|winter)(?:[ -]+(?:a|b|c))?[ ,/-]+20\d{2}|20\d{2}[ /-]+(?:spring|summer|fall|autumn|winter))\b", re.I)


def schedule_year(season, today=None):
    today = today or datetime.now(ZoneInfo("America/New_York")).date()
    return today.year + int(today.month > {"spring": 5, "summer": 8, "fall": 12}[season])


def practice_context(text):
    return "\n".join(line for line in text.splitlines() if not TERM.search(line))


def practice_reply(text, advisor=""):
    if not text:
        return text
    supplied = {m.group().lower() for m in TERM.finditer(advisor)}
    return TERM.sub(lambda m: m.group() if m.group().lower() in supplied else "next semester", text)
