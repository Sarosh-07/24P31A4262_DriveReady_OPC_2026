import sqlite3
from pathlib import Path
DB=Path(__file__).parent/'tasks.db'
def connect():
    con=sqlite3.connect(DB); con.row_factory=sqlite3.Row; return con
def init_db():
    with connect() as con:
        con.execute('''CREATE TABLE IF NOT EXISTS tasks(id INTEGER PRIMARY KEY AUTOINCREMENT,title TEXT NOT NULL,details TEXT,due_date TEXT,importance TEXT,hours REAL,completed INTEGER DEFAULT 0)''')
def add_task(title,details,due_date,importance,hours):
    with connect() as con: con.execute('INSERT INTO tasks(title,details,due_date,importance,hours) VALUES(?,?,?,?,?)',(title,details,due_date,importance,hours))
def get_tasks():
    with connect() as con: return [dict(r) for r in con.execute('SELECT * FROM tasks ORDER BY id DESC')]
def update_task(task_id,completed):
    with connect() as con: con.execute('UPDATE tasks SET completed=? WHERE id=?',(int(completed),task_id))
def delete_task(task_id):
    with connect() as con: con.execute('DELETE FROM tasks WHERE id=?',(task_id,))
