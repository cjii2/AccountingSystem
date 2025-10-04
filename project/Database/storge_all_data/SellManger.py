import sqlite3
from tkinter import messagebox
# الكلاس الخاص بحفظ البيانات الخاصة بالبيع
class payments():
    def __init__(self, db=None, c=None):
        if db and c:
            # جاي من connectALLdata
            self.db = db
            self.c = c
        else:
            # لو انشأت الكلاس لحاله
            self.db = sqlite3.connect("Product_Table_Fields.db",timeout=10,check_same_thread=False)
            self.c = self.db.cursor()
        

        self.c.execute(
            """
            CREATE TABLE IF NOT EXISTS Sales_Table_Fields (
                Sale_ID INTEGER PRIMARY KEY AUTOINCREMENT,
                payment_ID_ INTEGER,
                debtBuyedProductID INTEGER,
                product_name TEXT,
                product_quantity REAL,
                product_price REAL,
                product_type TEXT,
                product_required INTEGER,
                product_supplier TEXT,
                product_total_quantity REAL,
                product_price_total REAL,
                buying_price REAL,
                storage_name TEXT,
                Debt REAL,
                Paid REAL,
                TotalPaidDebt REAL,
                SaleQuantity REAL,
                NameOfDebtor TEXT,
                ChoicedType TEXT,
                FOREIGN KEY (payment_ID_) REFERENCES Product_Table_Fields(Product_ID),
                FOREIGN KEY (debtBuyedProductID) REFERENCES DebtBuyedTable(buy_ID)
            )
            """
        )
        self.db.commit()

    def AddPaymentHistory(self, ID,saleqty,ChoicedType):
            
        if ChoicedType == "normal":
            qoury = """
            INSERT INTO Sales_Table_Fields (
                SaleQuantity,
                ChoicedType,
                payment_ID_
            ) VALUES (?, ?, ?)
            """
            values = (saleqty, ChoicedType, ID)

        elif ChoicedType == "prductBuyedDebt":
            qoury = """
            INSERT INTO Sales_Table_Fields (
                SaleQuantity,
                ChoicedType,
                debtBuyedProductID
            ) VALUES (?, ?, ?)
            """
            values = (saleqty, ChoicedType, ID)
        else:
            messagebox.showerror("خطأ"," حدث خطأ غير معروف، يرجى المحاولة مرة أخرى أو التواصل مع الدعم الفني. ")
            return

        # تنفيذ
        self.c.execute(qoury, values)
        self.db.commit()

    def DebtPaid(self, ID,name,qty,price,type,saleqty,productSupplier,totalSellPrice,totalQty,buyPrice,storageName,debt,NameOfDebtor):
        self.c.execute(
            """
            INSERT INTO Sales_Table_Fields (
                payment_ID_,
                product_name,
                product_quantity,
                product_price,
                product_type,
                SaleQuantity,
                product_supplier,
                product_total_quantity,
                product_price_total,
                buying_price,
                storage_name,
                Debt,
                NameOfDebtor
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            ( ID,name,qty,price,type,saleqty,productSupplier,totalQty,totalSellPrice,buyPrice,storageName,debt,NameOfDebtor,),
        )
        self.db.commit()
    
    def GetSellHistory(self):
        pass
    def DeleteSellHistory(self):
        pass
    def UpdateSellHistory(self):
        pass
    def SearchSellHistory(self):
        pass

    def close_connection(self):
        self.db.commit()
        self.c.close()
        self.db.close()
