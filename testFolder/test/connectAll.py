import sqlite3
from .DATABASEONE import databaseone
from .DATABASETOW import Databasetow
class ConnectAll:
    def __init__(self):
        self.db = sqlite3.connect('databases.db')
        self.c = self.db.cursor()
    def connect(self):
        self.users = databaseone(c=self.c, db=self.db)
        self.games = Databasetow(c=self.c, db=self.db)
        self.db.commit()
        self.db.close()
    def databaseonedef(self):
        self.users.InsertData()
    

if __name__ == "__main__":
    app = ConnectAll()
    app.connect()