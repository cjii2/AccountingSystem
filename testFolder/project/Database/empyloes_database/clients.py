import sqlite3

class EmployeeManage:
    def __init__(self, employee_db_name="Employee_Table_Fields.db"):
        self.db = sqlite3.connect(employee_db_name)
        self.c = self.db.cursor()

        self.c.execute("""
            CREATE TABLE IF NOT EXISTS Employee_Table_Fields (
                Employee_ID INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT,
                phone_number TEXT,
                email TEXT UNIQUE,
                address TEXT,
                gender TEXT,
                birth_date TEXT,
                salary REAL,
                hire_date TEXT,
                department TEXT,
                position TEXT,
                employee_status TEXT,
                emergency_contact TEXT,
                created_at TEXT,
                updated_at TEXT
                )
                    """)


        self.db.commit()

    def add_employee(self,
                     full_name,
                     phone_number,
                     email,
                     address,
                     gender,
                     birth_date,
                     salary,
                     hire_date,
                     department,
                     position,
                     employee_status,
                     emergency_contact):
        try:
            self.c.execute("""
                INSERT INTO Employee_Table_Fields 
                (full_name, phone_number, email, address, gender, birth_date, salary, hire_date, department, position, employee_status, emergency_contact, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
            """, (full_name, phone_number, email, address, gender, birth_date, salary, hire_date, department, position, employee_status, emergency_contact))
            self.db.commit()
            return True
        except sqlite3.IntegrityError as e:
            self.db.rollback()
            raise ValueError(f"خطأ في البيانات: {str(e)}")
        except Exception as e:
            self.db.rollback()
            raise Exception(f"خطأ في قاعدة البيانات: {str(e)}")

    def get_employee_by_id(self, employee_id):
        try:
            self.c.execute("""
                SELECT * FROM Employee_Table_Fields WHERE Employee_ID = ?
            """, (employee_id,))
            result = self.c.fetchone()
            return result
        except Exception as e:
            raise Exception(f"خطأ في استرجاع البيانات: {str(e)}")
            

    def delete_employee(self, employee_id):
        try:
            self.c.execute("DELETE FROM Employee_Table_Fields WHERE Employee_ID = ?", (employee_id,))
            self.db.commit()
            return True
        except Exception as e:
            self.db.rollback()
            raise Exception(f"خطأ في حذف الموظف: {str(e)}")

    def update_employee(self, 
                        employee_id,
                        full_name,
                        phone_number,
                        email,
                        address,
                        gender,
                        birth_date,
                        salary,
                        department,
                        position,
                        emergency_contact):
        """تحديث بيانات الموظف - لا يمكن تعديل الـ ID"""
        try:
            self.c.execute("""
                UPDATE Employee_Table_Fields 
                SET full_name = ?, 
                    phone_number = ?, 
                    email = ?, 
                    address = ?, 
                    gender = ?, 
                    birth_date = ?, 
                    salary = ?, 
                    department = ?, 
                    position = ?, 
                    emergency_contact = ?, 
                    updated_at = CURRENT_TIMESTAMP
                WHERE Employee_ID = ?
            """, (full_name, phone_number, email, address, gender, birth_date, 
                  salary, department, position, emergency_contact, employee_id))
            
            self.db.commit()
            return True
            
        except sqlite3.IntegrityError as e:
            self.db.rollback()
            raise ValueError(f"خطأ في البيانات: {str(e)}")
        except Exception as e:
            self.db.rollback()
            raise Exception(f"خطأ في تحديث البيانات: {str(e)}")

    def get_all_employees(self):
        """الحصول على جميع الموظفين"""
        try:
            self.c.execute("SELECT * FROM Employee_Table_Fields")
            result = self.c.fetchall()
            return result
        except Exception as e:
            raise Exception(f"خطأ في استرجاع البيانات: {str(e)}")
        
    def search_query(self, search_entry):
        self.c.execute("""
            SELECT ea.status,
                ea.reason,
                ea.status_time,
                etf.full_name
            FROM Employee_Table_Fields etf
            JOIN Employee_Attendance ea ON ea.employee_id = etf.Employee_ID
            WHERE etf.full_name LIKE ? COLLATE NOCASE
            ORDER BY etf.full_name
            LIMIT 100
        """, (f"%{search_entry}%",))
        return self.c.fetchall()
    
    # def search_by_combobox(self, search_combobox_value):
    #     self.c.execute("""
    #         SELECT ea.status,
    #             ea.reason,
    #             ea.status_time,
    #             etf.full_name
    #         FROM Employee_Table_Fields etf
    #         JOIN Employee_Attendance ea ON ea.employee_id = etf.Employee_ID
    #         WHERE ea.status LIKE ? COLLATE NOCASE
    #         ORDER BY ea.status
    #         LIMIT 100
    #     """, (f"%{search_combobox_value}%",))
    #     return self.c.fetchall()
    
    def seach_employees(self,search_entry):
        try:
            self.c.execute("SELECT Employee_ID, full_name, phone_number, department, position, salary FROM Employee_Table_Fields WHERE full_name LIKE ? ORDER BY full_name LIMIT 100;",(f"%{search_entry}%",))
            return self.c.fetchall()
        
        except Exception as e:
            print(f"error in searching employees database: {(e)}")



    def close_connection(self):
        self.db.close()
