import sqlite3

conn = sqlite3.connect("monitor.db", check_same_thread=False)
c = conn.cursor()

c.execute("""CREATE TABLE IF NOT EXISTS metrics (id INTEGER PRIMARY KEY, ts REAL, cpu REAL, ram REAL, disk REAL)""")
c.execute("""CREATE TABLE IF NOT EXISTS incidents (id INTEGER PRIMARY KEY, ts REAL, type TEXT, detail TEXT)""")
c.execute("""CREATE TABLE IF NOT EXISTS actions (id INTEGER PRIMARY KEY, ts REAL, incident_id INTEGER, action TEXT, result TEXT)""")
conn.commit()

def insert_metric(m):
    c.execute("INSERT INTO metrics (ts,cpu,ram,disk) VALUES (?,?,?,?)", (m['ts'], m['cpu'], m['ram'], m['disk']))
    conn.commit()

def insert_incident(incident):
    c.execute("INSERT INTO incidents (ts,type,detail) VALUES (?,?,?)", (incident['ts'], incident['type'], incident['detail']))
    conn.commit()
    return c.lastrowid

def insert_action(action):
    c.execute("INSERT INTO actions (ts,incident_id,action,result) VALUES (?,?,?,?)",
              (action['ts'], action['incident_id'], action['action'], action['result']))
    conn.commit()
