import sqlite3,json
from app.config import DATABASE_PATH
def connect():
    c=sqlite3.connect(DATABASE_PATH);c.row_factory=sqlite3.Row;return c
def init_db():
    with connect() as c:
        c.execute('CREATE TABLE IF NOT EXISTS strategies (id TEXT PRIMARY KEY, created_at TEXT, idea TEXT, industry TEXT, status TEXT, data_json TEXT)')
def save_strategy(i,t,idea,industry,status,data):
    with connect() as c:c.execute('INSERT OR REPLACE INTO strategies VALUES(?,?,?,?,?,?)',(i,t,idea,industry,status,json.dumps(data,ensure_ascii=False)))
def update_strategy(i,status,data):
    with connect() as c:c.execute('UPDATE strategies SET status=?,data_json=? WHERE id=?',(status,json.dumps(data,ensure_ascii=False),i))
def get_strategy(i):
    with connect() as c:r=c.execute('SELECT * FROM strategies WHERE id=?',(i,)).fetchone()
    if not r:return None
    d=dict(r);d['data']=json.loads(d.pop('data_json'));return d
def list_strategies(limit=30):
    with connect() as c:r=c.execute('SELECT id,created_at,idea,industry,status FROM strategies ORDER BY created_at DESC LIMIT ?',(limit,)).fetchall()
    return [dict(x) for x in r]
