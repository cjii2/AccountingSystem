# import sqlite3

# class buy_product:
#     def __init__(self):
#         self.db = sqlite3.connect("Product_Table_Fields.db")
#         self.c = self.db.cursor()

#         self.c.execute("""
#             CREATE TABLE IF NOT EXISTS Buy_Table_Fields (
#                 buy_ID INTEGER PRIMARY KEY AUTOINCREMENT,
#                 the_buy_product_id INTEGER,
#                 buy_product_quantity REAL,
#                 buy_product_price REAL,
#                 buy_datatime TEXT,
#                 when_time TEXT
#                 FOREIGN KEY (the_buy_product_id) REFERENCES Product_Table_Fields(Product_ID)
#             )
#             """)
        
#     def buy_product(self,ID,buying ,quantity ,datetime,when_time):
#         self.c.execute("""INSERT INTO Buy_Table_Fields (the_buy_product_id, 
#                                                         buy_product_quantity,
#                                                         buy_product_price,
#                                                         buy_datatime,
#                                                         when_time
#                                                         FROM Buy_Table_Fields s
#                                                         LEFT JOIN Product_Table_Fields p
#                                                         ON s.payment_ID = p.Product_ID) VALUE(?,?,?,?,?)""",(ID, buying, quantity, datetime, when_time))
#         self.db.commit()
