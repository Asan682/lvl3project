import sqlite3

class DB_Manager:
    def __init__(self, database):
        self.database = database
        
    def create_table(self):
        conn = sqlite3.connect(self.database)
        with conn:
            conn.execute('''CREATE TABLE IF NOT EXISTS raspisanie
                            (id INTEGER PRIMARY KEY AUTOINCREMENT,
                             group_name TEXT NOT NULL,
                             time TEXT NOT NULL,
                             day TEXT NOT NULL)''')
        conn.close()

    def add_lesson(self, group_name, time, day):
        conn = sqlite3.connect(self.database)
        with conn:
            conn.execute('''INSERT INTO raspisanie (group_name, time, day) 
                            VALUES (?, ?, ?)''', (group_name, time, day))
        conn.close()
    
    def get_schedule(self, group_name):
        conn = sqlite3.connect(self.database)
        with conn:
            cursor = conn.execute('''SELECT time, day FROM raspisanie 
                                     WHERE group_name = ?''', (group_name,))
            schedule = cursor.fetchall()
        conn.close()
        return schedule
    
manager = DB_Manager('raspisanie.db')