import sqlite3
import os


class Database:
    def __init__(self):
        # Always create DB in same folder as project
        base_dir = os.path.dirname(os.path.abspath(__file__))
        db_path = os.path.join(base_dir, "passwords.db")

        self.conn = sqlite3.connect(db_path)
        self.cursor = self.conn.cursor()

        self.create_table()

        message = "[DB] Connected at: " + db_path
        with open("db_log.txt", "w") as f:
         f.write(message)

    def create_table(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS passwords (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            website TEXT NOT NULL,
            username TEXT NOT NULL,
            password TEXT NOT NULL,
            category TEXT,
            date_added TEXT
        )
        """)
        self.conn.commit()

    def add_record(self, website, username, password, category, date):
        self.cursor.execute("""
        INSERT INTO passwords (website, username, password, category, date_added)
        VALUES (?, ?, ?, ?, ?)
        """, (website, username, password, category, date))

        self.conn.commit()
        print("[DB] Record saved")

    def get_all(self):
        return self.cursor.execute("SELECT * FROM passwords").fetchall()

    def delete_record(self, record_id):
        self.cursor.execute("DELETE FROM passwords WHERE id=?", (record_id,))
        self.conn.commit()

    def search(self, keyword):
        return self.cursor.execute("""
        SELECT * FROM passwords
        WHERE website LIKE ? OR username LIKE ?
        """, (f"%{keyword}%", f"%{keyword}%")).fetchall()