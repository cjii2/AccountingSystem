# # ديون شراء بضاعه
# import sqlite3
# import pandas as pd
# from tkinter import messagebox
# class DebtBuyedManger:
#     def __init__(self, db=None, c=None):
#         if db and c:
#             # جاي من connectALLdata
#             self.db = db
#             self.c = c
#         else:
#             # لو انشأت الكلاس لحاله
#             self.db = sqlite3.connect("Product_Table_Fields.db",timeout=10,check_same_thread=False)
#             self.c = self.db.cursor()

#         self.c.execute("""CREATE TABLE IF NOT EXISTS DebtBuyedTable(
#             storge_ID_ INTEGER UNIQUE,
#                 buy_ID INTEGER PRIMARY KEY AUTOINCREMENT,
#                 product_name TEXT,
#                 product_quantity REAL,
#                 product_price REAL,
#                 product_type TEXT,
#                 product_required INTEGER,
#                 product_supplier TEXT,
#                 product_total_quantity REAL,
#                 product_price_total REAL,
#                 buying_price REAL,
#                 storage_name TEXT,
#                 Debt REAL,
#                 Paid REAL,
#                 TotalPaidDebt REAL,
#                 SaleQuantity REAL,
#                 NameOfDebtSupplier TEXT,
#                 productSatuts TEXT,
#                 status TEXT,
#                 note TEXT,
#                 datetime TEXT,
#                 request_date TEXT,
#                 PayLastTimeWhen TEXT
#                 )
#                 """
#             )
#     def BuyDebtProduct(self, name, quantity, price, type_, required, total_quantity, buying_price, debt, name_of_debt_supplier,
#                    productSatuts, status, note, WhenTime, request_date):
#         self.c.execute("""INSERT INTO DebtBuyedTable 
#             (product_name, product_quantity, product_price, product_type, 
#             product_required, product_supplier, product_total_quantity, buying_price, 
#             Debt, productSatuts, status, note, datetime, request_date)
#             VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
#             (
#                 name, quantity, price, type_,
#                 required, name_of_debt_supplier, total_quantity, buying_price,
#                 debt, productSatuts, status, note,
#                 WhenTime, request_date
#             )
#         )
#         self.db.commit()


#     def BuyDebtProductWithStorge(self, ID, name, quantity, price, type_, required, total_quantity, buying_price, debt, 
#                                 name_of_debt_supplier, productSatuts, status, note, WhenTime, request_date):
#         self.c.execute("""INSERT INTO DebtBuyedTable 
#             (storge_ID_, product_name, product_quantity, product_price, product_type, 
#             product_required, product_supplier, product_total_quantity, buying_price, 
#             Debt, productSatuts, status, note, datetime, request_date) 
#             VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
#             (
#                 ID, name, quantity, price, type_,
#                 required, name_of_debt_supplier, total_quantity, buying_price,
#                 debt, productSatuts, status, note,
#                 WhenTime, request_date
#             )
#         )
#         self.db.commit()

#     def UpdateDebtIntoWhenPay(self,ent,ID):
#         self.c.execute("UPDATE DebtBuyedTable SET ")
#     def GetDebtByID(self,ID):
#         self.c.execute("SELECT * FROM DebtBuyedTable WHERE buy_ID=?",(ID,))
#         return self.c.fetchone()
#     def GetDebtForm(self):
#         self.c.execute("""SELECT * FROM DebtBuyedTable""")
#         return self.c.fetchall()
#     def ReaideWhereDebtAre(self):
#         self.c.execute("SELECT product_name,productSatuts,status FROM DebtBuyedTable WHERE productSatuts='دين' ")
#         return self.c.fetchall()
#     def ReaideWhereDebtAreChecked(self):
#         self.c.execute("SELECT buy_ID,product_name,product_total_quantity,status,product_supplier,buying_price ,product_price,product_type FROM DebtBuyedTable WHERE status in ('نفاذ قريب/دين','نفاذ قريب','نفذ') ")
#         return self.c.fetchall()
#     def ReaideDebtProductForInsert(self,ID):
#         self.c.execute("SELECT buy_ID,product_name,product_total_quantity,status,product_supplier,buying_price ,product_price,product_type FROM DebtBuyedTable WHERE buy_ID=?",(ID,))
#         return self.c.fetchone()
#     # ========================================
#     # هنا للبيع
#     def InsertDataToSell(self,ID):
#         self.c.execute("SELECT buy_ID,product_name,product_total_quantity,status,product_supplier,buying_price ,product_price,product_type FROM DebtBuyedTable WHERE buy_ID=?",(ID,))
#         return self.c.fetchone()
#     def UpdateQuantity(self,ID,price,quantity,date):
#         # هاذي داله عشان نحسب قيمه حقت الكمية المخزنة ونضيف كمية جديدة للمنتج ونحفظها في قيمه حقت الكمية المخزنة
#         data = pd.read_sql("SELECT product_total_quantity FROM DebtBuyedTable WHERE buy_ID=?", 
#                        self.db, params=(ID,))
#         current_value = data["product_total_quantity"].iloc[0]
#         finalMathed = float(current_value) + float(quantity)

        

#         self.c.execute("UPDATE DebtBuyedTable SET product_quantity=?,product_total_quantity=? ,product_price=?,datetime=? WHERE buy_ID=?",(finalMathed,finalMathed,price,date,ID))
#         self.db.commit()
#     def AddSellHistoryIntoSellManger(self,ID):
#         self.c.execute("""SELECT buy_ID, product_name, product_total_quantity, status, product_supplier,
#                        buying_price, product_price, product_type, storage_name FROM DebtBuyedTable WHERE buy_ID=?"""(ID,))
#         return self.c.fetchone()
#     def close_db(self):
#         self.c.close()
#         self.db.close()