import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import os

conn = sqlite3.connect("monitor.db")
df = pd.read_sql_query("SELECT ts,cpu,ram,disk FROM metrics ORDER BY ts", conn)
df['ts'] = pd.to_datetime(df['ts'], unit='s')

os.makedirs("dashboard/static", exist_ok=True)

plt.figure()
plt.plot(df['ts'], df['cpu'], label='CPU %')
plt.plot(df['ts'], df['ram'], label='RAM %')
plt.plot(df['ts'], df['disk'], label='Disk %')
plt.legend()
plt.xlabel("Time")
plt.ylabel("Usage %")
plt.title("System Resource Usage")
plt.savefig("dashboard/static/resource_usage.png")
