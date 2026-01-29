import sqlite3

class customer_manage_add_tables:
    def __init__(self , customer_db_name = "Customer_Table_Fields.db"):
        self.db = sqlite3.connect(customer_db_name)
        self.c = self.db.cursor()

        self.c.execute("""
        CREATE TABLE IF NOT EXISTS Customer_Table_Fields (
        Customer_ID INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_full_name TEXT,
        customer_phone_number TEXT,
        customer_email TEXT,
        customer_address TEXT,
        customer_datatime TEXT,
        customer_note TEXT
            )
            """)
        self.db.commit()


    def setup_mange_add_tables(self,
                            add_customer_full_name,
                            add_customer_phone_number,
                            add_customer_email,
                            add_customer_address,
                            add_customer_datatime,
                            add_customer_note
                            ):
        self.add_customer.c.execute("INSERT INTO Customer_Table_Fields (customer_full_name, customer_phone_number, customer_email, customer_address, customer_datatime, customer_note) VALUES (?, ?, ?, ?, ?, ?)",
                            (add_customer_full_name, add_customer_phone_number, add_customer_email, add_customer_address, add_customer_datatime, add_customer_note))
        self.add_customer.db.commit()
        
    def get_customer_by_id(self, customer_id):
        try:
            self.add_customer.c.execute("SELECT customer_full_name, customer_phone_number, customer_email, customer_address, customer_datatime, customer_note FROM Customer_Table_Fields WHERE Customer_ID = ?", (customer_id,))
            row = self.add_customer.c.fetchall()
        
            for item in row:
                print(item)
        except Exception as e:
            print(f"Error: {e}")

    def delete_customer(self, customer_id):
        self.add_customer.c.execute("DELETE FROM Customer_Table_Fields WHERE Customer_ID = ?", (customer_id,))
        self.add_customer.db.commit()
    
    def update_customer(self,
                        customer_id,
                        customer_full_name,
                        customer_phone_number,
                        customer_email,
                        customer_address,
                        customer_datatime,
                        customer_note):
        self.add_customer.c.execute("""
            UPDATE Customer_Table_Fields 
            SET customer_full_name = ?, customer_phone_number = ?, customer_email = ?, customer_address = ?, customer_datatime = ?, customer_note = ? WHERE Customer_ID = ?
            """, (customer_id), (
            customer_full_name, customer_phone_number, customer_email, 
            customer_address, customer_datatime, customer_note, customer_id
                ))
        self.add_customer.db.commit()
    
    def close_connection(self):
        self.add_customer.db.close()