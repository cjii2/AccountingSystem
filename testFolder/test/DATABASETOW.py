import mysql.connector
import os
import subprocess
import time
import atexit

class Databasetow:
    def __init__(self):
        self.mariadb_path = os.path.join(os.path.dirname(__file__), "mariadb")
        self.data_dir = os.path.join(self.mariadb_path, "data")
        self.cnf_path = os.path.join(self.mariadb_path, "my.cnf")
        self.proc = None
        self.db = None
        self.cursor = None
        self.start_mariadb()
        self.connect_db()

    def start_mariadb(self):
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
            # Initialize MariaDB data for Windows
            mariadb_exe = os.path.join(self.mariadb_path, "bin", "mariadbd.exe")
            init_cmd = [mariadb_exe, "--initialize-insecure", "--datadir=" + self.data_dir, "--console"]
            subprocess.run(init_cmd, cwd=self.mariadb_path)

        # Create my.ini if not exists (Windows uses my.ini instead of my.cnf)
        if not os.path.exists(self.cnf_path):
            with open(self.cnf_path, 'w') as f:
                f.write("""[mysqld]
datadir=./data
key_buffer_size=256M
max_connections=100
bind-address=127.0.0.1
port=3306
""")

        # Start MariaDB server
        mariadb_exe = os.path.join(self.mariadb_path, "bin", "mariadbd.exe")
        cmd = [mariadb_exe, "--defaults-file=" + self.cnf_path,
               "--basedir=" + self.mariadb_path,
               "--datadir=" + self.data_dir]
        self.proc = subprocess.Popen(cmd, cwd=self.mariadb_path)
        time.sleep(10)  # Wait longer for server to start on Windows
        atexit.register(self.stop_mariadb)

    def stop_mariadb(self):
        if self.proc:
            self.proc.terminate()
            self.proc.wait()

    def connect_db(self):
        # Create database if not exists
        temp_db = mysql.connector.connect(
            host="localhost",
            user="root",
            password=""
        )
        temp_cursor = temp_db.cursor()
        temp_cursor.execute("CREATE DATABASE IF NOT EXISTS simple_app")
        temp_db.close()

        self.db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="simple_app"
        )
        self.cursor = self.db.cursor()

        # Create table if not exists
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS GAME (
            WIN_LOSE_id INTEGER PRIMARY KEY AUTO_INCREMENT,
            wins REAL,
            losses REAL
        )""")
        self.db.commit()

    def insert_game(self, wins, losses):
        self.cursor.execute("INSERT INTO GAME (wins, losses) VALUES (%s, %s)", (wins, losses))
        self.db.commit()

    def show_games(self):
        self.cursor.execute("SELECT * FROM GAME")
        return self.cursor.fetchall()