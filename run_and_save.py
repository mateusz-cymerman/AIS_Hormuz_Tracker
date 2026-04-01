import asyncio
import json
import sqlite3
import threading
import tkinter as tk
from gui_monitor import HormuzRadarApp
from connector import monitor_hormuz

# main database file
DB_NAME = "ais_history.db"

# Creating if database doesn't exist
def setup_database():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS ais_messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            mmsi TEXT,
            msg_type TEXT,
            raw_json TEXT
        )
    ''')
    conn.commit()
    conn.close()

# saving data in our database
def save_to_db(data):
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        mmsi = str(data.get('MetaData', {}).get('MMSI', 'Unknown'))
        msg_type = data.get('MessageType', 'Unknown')
        raw_json = json.dumps(data)
        
        cursor.execute(
            "INSERT INTO ais_messages (mmsi, msg_type, raw_json) VALUES (?, ?, ?)",
            (mmsi, msg_type, raw_json)
        )
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"[ERROR DB]: {e}")

# for every signal from monitor_hormuz
# save in database and update GUI
async def run_app_and_logger(app):
    print("Starting saving to database.")
    
    async for data in monitor_hormuz():

        save_to_db(data)
        app.root.after(0, app.process_data, data)


def start_asyncio_thread(app):
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    loop.run_until_complete(run_app_and_logger(app))

if __name__ == "__main__":
    setup_database()

    root = tk.Tk()
    app = HormuzRadarApp(root)
    
    app.thread = threading.Thread(target=start_asyncio_thread, args=(app,), daemon=True)
    app.thread.start()

    print(f"System is ready, saving to {DB_NAME}")
    root.mainloop()