import sqlite3
import datetime

dt = 18000  # смещение часового пояса в секундах (UTC+5)


def dateToday():
    return str(datetime.datetime.utcfromtimestamp(
        datetime.datetime.timestamp(datetime.datetime.today()) + dt
    ).strftime('%H:%M:%S %d-%m-%Y'))


def get_date(tms):
    return str(datetime.datetime.utcfromtimestamp(tms).strftime('%H:%M:%S %d-%m-%Y'))


def add_notes(note: str) -> bool:
    if note:
        date = str(datetime.datetime.timestamp(datetime.datetime.today()) + dt)
        with sqlite3.connect('usNotes.db') as db:
            sql = db.cursor()
            sql.execute("INSERT INTO notes(note, date) VALUES (?, ?)", (note, date))
            db.commit()
        return True
    return False


def listNotesFunc():
    with sqlite3.connect('usNotes.db') as db:
        sql = db.cursor()
        sql.execute("SELECT * FROM notes ORDER BY date")
        return sql


def del_note(noteId) -> bool:
    if noteId:
        with sqlite3.connect('usNotes.db') as db:
            sql = db.cursor()
            sql.execute("DELETE FROM notes WHERE id_note=?", (noteId,))
            db.commit()
        return True
    return False


def changeType_note(noteId, done) -> bool:
    if done == 0:
        done = 1
    else:
        done = 0
    if noteId:
        with sqlite3.connect('usNotes.db') as db:
            sql = db.cursor()
            sql.execute("UPDATE notes SET done=? WHERE id_note=?", (done, noteId))
            db.commit()
        return True
    return False


def update_note(noteId, new_text) -> bool:
    if noteId and new_text.strip():
        with sqlite3.connect('usNotes.db') as db:
            sql = db.cursor()
            sql.execute("UPDATE notes SET note=? WHERE id_note=?", (new_text, noteId))
            db.commit()
        return True
    return False