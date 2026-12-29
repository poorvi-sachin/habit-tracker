import sqlite3
from datetime import date, timedelta

import pandas as pd
import streamlit as st


@st.cache_resource
def get_db():
    db = sqlite3.connect("habits.db", check_same_thread=False)
    db.execute("PRAGMA foreign_keys = ON")
    db.executescript("""
        CREATE TABLE IF NOT EXISTS habits (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL UNIQUE,
            created TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS logs (
            habit_id INTEGER REFERENCES habits(id) ON DELETE CASCADE,
            day TEXT NOT NULL,
            PRIMARY KEY (habit_id, day)
        );
    """)
    return db


def done_days(db, habit_id):
    rows = db.execute("SELECT day FROM logs WHERE habit_id = ?", (habit_id,))
    return {date.fromisoformat(r[0]) for r in rows}


def streak(days, today):
    # An unchecked today doesn't break the streak until the day is over
    d = today if today in days else today - timedelta(1)
    count = 0
    while d in days:
        count, d = count + 1, d - timedelta(1)
    return count


def toggle(db, habit_id, day, key):
    with db:
        if st.session_state[key]:
            db.execute("INSERT OR IGNORE INTO logs VALUES (?, ?)", (habit_id, day))
        else:
            db.execute("DELETE FROM logs WHERE habit_id = ? AND day = ?", (habit_id, day))


st.set_page_config(page_title="Habit Tracker")
st.title("Habit Tracker")
db = get_db()
today = date.today()

with st.form("add", clear_on_submit=True):
    name = st.text_input("New habit").strip()
    if st.form_submit_button("Add habit") and name:
        with db:
            db.execute("INSERT OR IGNORE INTO habits (name, created) VALUES (?, ?)",
                       (name, today.isoformat()))

habits = db.execute("SELECT id, name, created FROM habits ORDER BY id").fetchall()
if not habits:
    st.info("Add your first habit above.")
    st.stop()

week = [today - timedelta(i) for i in range(6, -1, -1)]
weekly = {d: 0 for d in week}

st.subheader("Today")
for habit_id, name, created in habits:
    key = f"done-{habit_id}-{today}"
    check, current, rate, remove = st.columns([4, 2, 2, 1])
    check.checkbox(name, value=today in done_days(db, habit_id), key=key,
                   on_change=toggle, args=(db, habit_id, today.isoformat(), key))

    days = done_days(db, habit_id)
    tracked = (today - date.fromisoformat(created)).days + 1
    current.metric("Streak", f"{streak(days, today)} d")
    rate.metric("Completion", f"{len(days) / tracked:.0%}")
    if remove.button("Delete", key=f"del-{habit_id}"):
        with db:
            db.execute("DELETE FROM habits WHERE id = ?", (habit_id,))
        st.rerun()

    for d in week:
        weekly[d] += d in days

st.subheader("Last 7 days")
st.bar_chart(pd.DataFrame(
    {"Completed": list(weekly.values())},
    index=[d.isoformat() for d in week],
))