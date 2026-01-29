import sqlite3
import os
from .clients import EmployeeManage
from datetime import datetime
class cheekdate():
    def __init__(self):
        # تحديد المسار المطلق لقاعدة البيانات
        db_path = os.path.abspath("Employee_Table_Fields.db")
        
        # استخدام نفس قاعدة البيانات التي يستخدمها EmployeeManage
        self.conn = sqlite3.connect(db_path)
        self.c = self.conn.cursor()
        self.employee_manager = EmployeeManage(employee_db_name=db_path)
        self.now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # إنشاء جدول منفصل لبيانات الحضور والغياب
        self.c.execute("""CREATE TABLE IF NOT EXISTS Employee_Attendance (
            id_cheek_database INTEGER PRIMARY KEY AUTOINCREMENT,
            employee_id INTEGER, 
            status TEXT,
            satuts_value TEXT,
            status_time TEXT,
            reason TEXT,
            time_in TEXT,
            time_out TEXT,
            FOREIGN KEY (employee_id) REFERENCES Employee_Table_Fields(Employee_ID)
        )""")
        self.conn.commit()
    
    def add_pertintance(self,employee_id ,status,reason):
        self.c.execute("INSERT INTO Employee_Attendance (employee_id, status, reason ,status_time) VALUES (?,?,?,?) ",(employee_id, status, reason,self.now ))
        self.conn.commit()

    def delete_pertintance(self,id_cheek_database):
        self.c.execute("DELETE FROM Employee_Attendance WHERE employee_id=?", (id_cheek_database,))
        self.conn.commit()
    
    def math_persistent_type(self):
        self.c.execute("""
            SELECT Employee_Table_Fields.full_name, 
                Employee_Attendance.status, 
                Employee_Attendance.status_time, 
                Employee_Attendance.reason
            FROM Employee_Attendance
            JOIN Employee_Table_Fields 
            ON Employee_Attendance.employee_id = Employee_Table_Fields.Employee_ID
        """)
        records = self.c.fetchall()
        return records

    def close_connection(self):
        # إغلاق الاتصال بالقاعدة
        self.conn.close()
        

