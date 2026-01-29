import mysql.connector

class databaseone:
    def __init__(self):
        self.db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="simple_app"
        )
        self.cursor = self.db.cursor()

        self.cursor.execute("""CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTO_INCREMENT,
            ID_game INTEGER,
            username VARCHAR(255),
            password VARCHAR(255),
            email VARCHAR(255),
            wins REAL,
            losses REAL
        )""")
        self.db.commit()

    def insert_user(self, username, password, email):
        self.cursor.execute("INSERT INTO users (username, password, email) VALUES (%s, %s, %s)", (username, password, email))
        self.db.commit()

    def insert_game(self):
        # Assuming this links games to users, but for simplicity, perhaps insert a game entry
        # Since DATABASETOW handles games, this might be obsolete, but kept for compatibility
        pass  # Or remove if not needed

    def read_all(self):
        self.cursor.execute("""
            SELECT users.id, users.username, users.password, users.email, users.wins, users.losses
            FROM users
        """)
        rows = self.cursor.fetchall()
        for row in rows:
            print(row)

    def show_users(self):
        self.cursor.execute("SELECT * FROM users")
        return self.cursor.fetchall()

