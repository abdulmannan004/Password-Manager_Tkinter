from database import Database


class AppController:
    def __init__(self):
        self.db = Database()

    def add_password(self, website, username, password, category, date):
        self.db.add_record(website, username, password, category, date)
        print("[DB] Password saved")

    def get_passwords(self):
        return self.db.get_all()
    def delete_password(self, record_id):
       self.db.delete_record(record_id)