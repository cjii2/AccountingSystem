# import pandas as pd
# from ..DataBaseOfStorge import payments
# from ..DataBaseOfStorge import DebtBuyedManger
# import sqlite3

# class MathProducts:
#     def __init__(self,c=None,db=None):
#         if db and c:
#             # جاي من connectALLdata
#             self.db = db
#             self.c = c
#         else:
#             # لو انشأت الكلاس لحاله
#             self.db = sqlite3.connect("Product_Table_Fields.db",timeout=10,check_same_thread=False)
#             self.c = self.db.cursor()

#         self.payments = payments()
#         self.DebtBuy = DebtBuyedManger()
#     def MathSellerSistem(self, ProductQuantity,ProductTotalQuantity, ID):
#         self.ProductQuantity = ProductQuantity
#         self.ProductTotalQuantity = ProductTotalQuantity
#         self.ID = ID

#         self.c.execute(
#             "UPDATE Product_Table_Fields SET product_quantity = product_quantity - ? ,product_total_quantity = product_total_quantity - ?  WHERE Product_ID = ?",
#             (ProductQuantity,ProductTotalQuantity, ID)
#         )

        

#         # self.c.execute("""SELECT Product_ID FROM Product_Table_Fields WHERE Product_ID = ?""",(ID,))
#         # row = self.c.fetchall()
#         self.db.commit()
#         # for i, RR in enumerate(row):
#         self.payments.AddPaymentHistory(ID=ID, saleqty=ProductTotalQuantity,ChoicedType="normal")
#     def DeptMathSellerSystem(self,ID,SaleQty,HowManyMonth,NameOfDebtor):

#         self.c.execute(
#             "UPDATE Product_Table_Fields SET product_quantity = product_quantity - ? ,product_total_quantity = product_total_quantity - ?  WHERE Product_ID = ?",
#             (SaleQty,SaleQty, self.ID)
#         )
        
#         # self.c.execute("""SELECT * FROM Product_Table_Fields WHERE Product_ID = ?""", (self.ID,))
#         # rows = self.c.fetchone()
#         self.db.commit()
#         # for i,rows in enumerate(row):
#         self.payments.DebtPaid(ID=ID, saleqty=SaleQty,debt=HowManyMonth,NameOfDebtor=NameOfDebtor)
#     #========================================================
#     # بيع اغراض يلي بل اشتريتها بل دين
#     def MathDebtBuyedProduct(self,ID,ProductQuantity,ProductTotalQuantity):
#         self.c.execute(
#             "UPDATE DebtBuyedTable SET product_quantity = product_quantity - ? ,product_total_quantity = product_total_quantity - ?  WHERE buy_ID = ?",
#             (ProductQuantity,ProductTotalQuantity, ID)
#         )
#         # data = self.DebtBuy.AddSellHistoryIntoSellManger(ID=ID)
#         # self.c.execute("""SELECT buy_ID FROM DebtBuyedTable WHERE buy_ID=?""",(ID,))
#         # row = self.c.fetchall()
#         self.db.commit()
#         # for i, R in enumerate(row):
#         self.payments.AddPaymentHistory(ID=ID,saleqty=ProductTotalQuantity,ChoicedType="prductBuyedDebt")
#     #========================================================
    
#     def close(self):
#         self.db.commit()
#         self.c.close()
#         self.db.close()

    
