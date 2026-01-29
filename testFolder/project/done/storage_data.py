# # from .materials import materials_manage_add_tables
# from datetime import datetime
# import sqlite3
# class storge_table:
#     def __init__(self):
#         self.db = sqlite3.connect("Product_Table_Fields.db")
#         self.c = self.db.cursor()
#         self.now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

#         self.c.execute("""
#             CREATE TABLE IF NOT EXISTS storge_product_fields (
#                 storge_ID INTEGER PRIMARY KEY AUTOINCREMENT,
#                 STORGE_NAME TEXT,
#                 STORGE_LOCATION TEXT,
#                 STORGE_BOSS TEXT,
#                 STORGE_NOTE TEXT,
#                 STORGE_WHEN_CREATED TEXT,
#                 INPUT TEXT,
#                 OUTPUT TEXT,
#                 ALL_TOTAL_QUANTITY REAL,
#                 ALL_PRICE REAL,
#                 ALL_PURCHASE REAL,
#                 ALL_SELLING REAL,
#                 ALERT TEXT
                

#             )
#             """)
#         self.db.commit()
#     def add_the_storge(self,storge_name,storge_location,boss,note):
#         self.c.execute("""INSERT INTO storge_product_fields(
#             STORGE_NAME,
#             STORGE_LOCATION,
#             STORGE_WHEN_CREATED,
#             STORGE_BOSS,
#             STORGE_NOTE
            
#         )VALUES(?,?,?,?,?)""",(storge_name,storge_location,self.now,boss,note))
#         self.db.commit()
#     def reaid_the_data_in_storge(self):
#         self.c.execute("SELECT * FROM storge_product_fields")
#         return self.c.fetchall()
    
#     def reaid_the_data_in_storge_With_ID(self,pid):
#         self.c.execute("SELECT * FROM storge_product_fields WHERE storge_ID=?",(pid,))
#         return self.c.fetchall()
#     def insert_into_combobox(self):
#         self.c.execute("SELECT STORGE_NAME ,storge_ID  FROM storge_product_fields")
#         return self.c.fetchall()
#     def editStorgeData(self,ID,NameEdit,LocationEdit,BossEdit,NoteEdit):
#         self.c.execute("UPDATE storge_product_fields SET STORGE_NAME=? ,STORGE_LOCATION=? ,STORGE_BOSS=?,STORGE_NOTE=? WHERE storge_ID=?",(NameEdit,LocationEdit,BossEdit,NoteEdit,ID))
#         self.db.commit()
#     def deleteStorgeData(self,ID):
#         self.c.execute("DELETE FROM storge_product_fields WHERE storge_ID=?", (ID,))
#         self.db.commit()

#     def close(self):
#         self.c.close()
#         self.db.close()

        