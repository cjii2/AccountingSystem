import sqlite3
import pandas as pd
from tkinter import messagebox
from datetime import datetime
class DataBaseOfStorge:
    def __init__(self):
        self.db = sqlite3.connect("Product_Table_Fields.db")
        self.c = self.db.cursor()

class MathProducts:
    def __init__(self):
        data = DataBaseOfStorge()
        self.db = data.db
        self.c = data.c

        self.payments = payments()
        self.DebtBuy = DebtBuyedManger()
    def DeptMathSellerSystem(self,ID,SaleQty,HowManyMonth,NameOfDebtor):

        self.c.execute(
            "UPDATE Product_Table_Fields SET product_quantity = product_quantity - ? ,product_total_quantity = product_total_quantity - ?  WHERE Product_ID = ?",
            (SaleQty,SaleQty, self.ID)
        )
        
        self.db.commit()
        self.payments.DebtPaid(ID=ID, saleqty=SaleQty,debt=HowManyMonth,NameOfDebtor=NameOfDebtor)
    #========================================================
    # بيع اغراض يلي بل اشتريتها بل دين
    # بيع اغراض يلي ماهي بل دين
    def MathSellerSistem(self, ProductQuantity,ProductTotalQuantity, ID):
        self.ProductQuantity = ProductQuantity
        self.ProductTotalQuantity = ProductTotalQuantity
        self.ID = ID

        self.c.execute(
            "UPDATE Product_Table_Fields SET product_quantity = product_quantity - ? ,product_total_quantity = product_total_quantity - ?  WHERE Product_ID = ?",
            (ProductQuantity,ProductTotalQuantity, ID)
        )

        self.db.commit()
        self.payments.AddPaymentHistory(ID=ID, saleqty=ProductTotalQuantity,ChoicedType="normal")

    def MathDebtBuyedProduct(self,ID,ProductQuantity,ProductTotalQuantity):
        self.c.execute(
            "UPDATE DebtBuyedTable SET product_quantity = product_quantity - ? ,product_total_quantity = product_total_quantity - ?  WHERE buy_ID = ?",
            (ProductQuantity,ProductTotalQuantity, ID)
        )

        self.db.commit()
        self.payments.AddPaymentHistory(ID=ID,saleqty=ProductTotalQuantity,ChoicedType="prductBuyedDebt")
    #========================================================
    
    def close(self):
        self.db.commit()
        self.c.close()
        self.db.close()

    

class materials_manage_add_tables:
    def __init__(self):
        data = DataBaseOfStorge()
        self.db = data.db
        self.c = data.c
        # product_ID=[0] , product_name=[1], product_quantity=[2], product_price=[3], product_status=[4], 
        # product_type=[5], product_required=[6], product_supplier=[7], product_request_date=[8], product_notes=[9],
        # product_datatime=[10] ,product_total_quantity=[11], product_price_total=[12], buying_price=[13],storage_name=[14],
        # storge_ID_[15],howManyMonth=[16],productStatusForRaiding=[17]
        self.c.execute("""
        CREATE TABLE IF NOT EXISTS Product_Table_Fields (
            Product_ID INTEGER PRIMARY KEY AUTOINCREMENT,
            product_name TEXT,
            product_quantity REAL,
            product_price REAL,
            product_status TEXT,
            product_type TEXT,
            product_required INTEGER,
            product_supplier TEXT,
            product_request_date TEXT,
            product_notes TEXT,
            product_datatime TEXT,
            product_total_quantity REAL,
            product_price_total REAL,
            buying_price REAL,
            storage_name TEXT,
            storge_ID_ INTEGER,
            howManyMonth INTEGER,
            productStatusForRaiding TEXT,
            DebtProducts_ID INTEGER,
            FOREIGN KEY(storge_ID_) REFERENCES storge_product_fields(storge_ID),
            FOREIGN KEY(DebtProducts_ID) REFERENCES DebtBuyedTable(buy_ID)
            
        )
        """)
        self.db.commit()

    def setup_manage_add_tables(self,
                                 name, quantity,total_quantity, price, status, type_,
                                 required, supplier, request_date,
                                 note,datatime,buying_price,stoarge_ID):
        self.c.execute("""
        INSERT INTO Product_Table_Fields (
            storge_ID_, product_name, product_quantity,product_total_quantity, product_price, product_status,
            product_type, product_required, product_supplier, product_request_date ,product_notes ,product_datatime ,buying_price
        ) VALUES (?,?, ?, ?, ?, ?, ?, ?, ?, ?,?,?,?)
        """, (stoarge_ID,name, quantity, total_quantity, price, status, type_, required, supplier, request_date, note, datatime,buying_price))
        self.db.commit()
    # ====================================================================================
    # للديون
    def saveDataWithOutStorge(self,
                                 name, quantity,total_quantity, price, status, type_,
                                 required, supplier, request_date,
                                 note,datatime,buying_price):
        self.c.execute("""
        INSERT INTO Product_Table_Fields (
            product_name, product_quantity,product_total_quantity, product_price, product_status,
            product_type, product_required, product_supplier, product_request_date ,product_notes ,product_datatime ,buying_price
        ) VALUES (?,?, ?, ?, ?, ?, ?, ?, ?, ?,?,?)
        """, (name, quantity, total_quantity, price, status, type_, required, supplier, request_date, note, datatime,buying_price))
        self.db.commit()
    def AddDebtBuyWithoutStorage(self,
                                 name, quantity,total_quantity, price, status, type_,
                                 required, supplier, request_date,
                                 note,datatime,buying_price,howManyMonth,statusforraiding):
        self.c.execute("""
        INSERT INTO Product_Table_Fields (
            product_name, product_quantity,product_total_quantity, product_price, product_status,
            product_type, product_required, product_supplier, product_request_date ,product_notes ,product_datatime ,buying_price,howManyMonth,productStatusForRaiding
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?,?,?,?,?,?)
        """, (name, quantity, total_quantity, price, status, type_, required, supplier, request_date, note, datatime,buying_price,howManyMonth,statusforraiding))
        self.db.commit()

    def InsertdebtToProduct(self):
        self.c.execute("SELECT buy_ID FROM DebtBuyedTable")
        row = self.c.fetchall()
        self.c.execute("INSERT INTO Product_Table_Fields (DebtProducts_ID) VALUES (?)",(row[1]))
        self.db.commit()

    

    
    # ====================================================================================
    # سستم بيع المنتجات

    def ReaidNormalProductToPending(self):
        self.c.execute("""
        SELECT 
            Product_ID,
            product_name,
            product_total_quantity,
            product_price,
            product_status,
            product_type
            FROM Product_Table_Fields

        """)
        return self.c.fetchall()
    def ReaidDebtProductToPending(self):
        self.c.execute("""SELECT buy_ID,
            product_name,
            product_total_quantity,
            product_Price,
            status,
            product_type FROM DebtBuyedTable""")
        return self.c.fetchall()
    def testReaid(self):
        self.c.execute("""select product_ID,product_name ,product_total_quantity,product_price, 
                       product_status ,product_type from Product_Table_Fields""")
        return self.c.fetchall()

    def ChoiceProductToPending(self,productID,choiceType):
        query = """
        SELECT 
            p.Product_ID,
            p.product_name,
            p.product_total_quantity,
            p.product_price,
            p.product_status,
            p.product_type,
            d.buy_ID,
            d.product_name,
            d.product_total_quantity,
            d.product_Price,
            d.status,
            d.product_type
            FROM Product_Table_Fields as p
            LEFT JOIN DebtBuyedTable as d 

        """

        if choiceType == "normal":  # اختار حسب المنتج
            query += " WHERE p.Product_ID=?"
        elif choiceType == "debt":  # اختار حسب الدين
            query += " WHERE d.buy_ID=?"

        self.c.execute(query, (productID,))
        return self.c.fetchone()
    # ====================================================================================
    # سستم مشتريات بل دين
    

    # +===================================================================================
    def get_product_by_id(self, product_id):
        self.c.execute("""
        SELECT * FROM Product_Table_Fields WHERE Product_ID = ?
        """, (product_id,))
        return self.c.fetchone()

    def delete_product(self, product_id):
        self.c.execute("DELETE FROM Product_Table_Fields WHERE Product_ID = ?", (product_id,))
        self.db.commit()

    def update_product(self, product_id, name, quantity,total_quantity, price, status, type_,
                       required, supplier,datetime, purchedPrice,notes):
        """تحديث منتج موجود"""
        self.c.execute("""
        UPDATE Product_Table_Fields SET
            product_name = ?, product_quantity = ?, product_total_quantity = ?, product_price = ?,
            product_status = ?, product_type = ?, product_required = ?,
            product_supplier = ?, product_notes = ?, product_request_date = ?,buying_price=?
            WHERE Product_ID = ?
            """, (name, quantity,total_quantity, price, status, type_, required, supplier, notes, datetime,purchedPrice, product_id))
        self.db.commit()

    def get_all_products(self):
        """جلب جميع المنتجات"""
        self.c.execute("""
            SELECT *
            FROM Product_Table_Fields p
            LEFT JOIN storge_product_fields s
            ON p.storge_ID_ = s.storge_ID
            ORDER BY p.Product_ID DESC
        """)
        return self.c.fetchall()

    def search_products(self, search_term):
        self.c.execute("""
        SELECT p.*, s.*
            FROM Product_Table_Fields p
            LEFT JOIN storge_product_fields s
            ON p.storge_ID_ = s.storge_ID
            WHERE p.product_name LIKE ? 
            OR p.product_type LIKE ? 
            OR p.product_supplier LIKE ? 
            OR s.STORGE_NAME LIKE ?
            ORDER BY p.Product_ID DESC
        """, (f'%{search_term}%', f'%{search_term}%', f'%{search_term}%', f'%{search_term}%'))

        return self.c.fetchall()


    def raied_all_data(self):
        self.c.execute("""
            SELECT *
            FROM Product_Table_Fields p
            LEFT JOIN storge_product_fields s
            ON p.storge_ID_ = s.storge_ID
            ORDER BY p.Product_ID DESC
        """)
        return self.c.fetchall()
    
    
    def rellode_data(self,ID,price,quantity,date):
        # هاذي داله عشان نحسب قيمه حقت الكمية المخزنة ونضيف كمية جديدة للمنتج ونحفظها في قيمه حقت الكمية المخزنة
        data = pd.read_sql("SELECT product_total_quantity FROM Product_Table_Fields WHERE Product_ID=?", 
                       self.db, params=(ID,))
        current_value = data["product_total_quantity"].iloc[0]
        finalMathed = float(current_value) + float(quantity)

        

        self.c.execute("UPDATE Product_Table_Fields SET product_quantity=?,product_total_quantity=? ,product_price=?,product_datatime=? WHERE Product_ID=?",(finalMathed,finalMathed,price,date,ID))
        self.db.commit()

    def raied_data_limit(self):
        self.c.execute("SELECT * FROM Product_Table_Fields WHERE product_total_quantity <= product_required")
        return self.c.fetchall()
    
    # هاذا يقرأ بس متوقف 
    def raied_stoping_data(self):
        self.c.execute("SELECT * FROM Product_Table_Fields WHERE product_status = 'متوقف'")
        return self.c.fetchall()
    
    def search_storage_only(self, selected):
        self.c.execute("""
            SELECT p.*, s.*
            FROM Product_Table_Fields p
            LEFT JOIN storge_product_fields s
            ON p.storge_ID_ = s.storge_ID
            WHERE s.STORGE_NAME LIKE ?
            ORDER BY p.Product_ID DESC
        """, (f"%{selected}%",))
        return self.c.fetchall()

    def raied_Unhaveing_storge_data(self):
        self.c.execute("""
            SELECT p.*, s.*
            FROM Product_Table_Fields p
            LEFT JOIN storge_product_fields s
            ON p.storge_ID_ = s.storge_ID
            WHERE s.storge_ID IS NULL
            ORDER BY p.Product_ID DESC
        """)
        return self.c.fetchall()

    def close(self):
        self.c.close()
        self.db.close()



class buy_product:
    def __init__(self):
        data = DataBaseOfStorge()
        self.db = data.db
        self.c = data.c

        self.c.execute("""
            CREATE TABLE IF NOT EXISTS Buy_Table_Fields (
                buy_ID INTEGER PRIMARY KEY AUTOINCREMENT,
                the_buy_product_id INTEGER,
                buy_product_quantity REAL,
                buy_product_price REAL,
                buy_datatime TEXT,
                when_time TEXT
                FOREIGN KEY (the_buy_product_id) REFERENCES Product_Table_Fields(Product_ID)
            )
            """)
        
    def buy_product(self,ID,buying ,quantity ,datetime,when_time):
        self.c.execute("""INSERT INTO Buy_Table_Fields (the_buy_product_id, 
                                                        buy_product_quantity,
                                                        buy_product_price,
                                                        buy_datatime,
                                                        when_time
                                                        FROM Buy_Table_Fields s
                                                        LEFT JOIN Product_Table_Fields p
                                                        ON s.payment_ID = p.Product_ID) VALUE(?,?,?,?,?)""",(ID, buying, quantity, datetime, when_time))
        self.db.commit()
    

class payments:
    def __init__(self):
        data = DataBaseOfStorge()
        self.db = data.db
        self.c = data.c

        self.c.execute(
            """
            CREATE TABLE IF NOT EXISTS Sales_Table_Fields (
                Sale_ID INTEGER PRIMARY KEY AUTOINCREMENT,
                payment_ID_ INTEGER,
                debtBuyedProductID INTEGER,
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


class DebtBuyedManger:
    def __init__(self):
        data = DataBaseOfStorge()
        self.db = data.db
        self.c = data.c

        self.c.execute("""CREATE TABLE IF NOT EXISTS DebtBuyedTable(
            storge_ID_ INTEGER UNIQUE,
                buy_ID INTEGER PRIMARY KEY AUTOINCREMENT,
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
                NameOfDebtSupplier TEXT,
                productSatuts TEXT,
                status TEXT,
                note TEXT,
                datetime TEXT,
                request_date TEXT,
                PayLastTimeWhen TEXT
                )
                """
            )
    def BuyDebtProduct(self, name, quantity, price, type_, required, total_quantity, buying_price, debt, name_of_debt_supplier,
                   productSatuts, status, note, WhenTime, request_date):
        self.c.execute("""INSERT INTO DebtBuyedTable 
            (product_name, product_quantity, product_price, product_type, 
            product_required, product_supplier, product_total_quantity, buying_price, 
            Debt, productSatuts, status, note, datetime, request_date)
            VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (
                name, quantity, price, type_,
                required, name_of_debt_supplier, total_quantity, buying_price,
                debt, productSatuts, status, note,
                WhenTime, request_date
            )
        )
        self.db.commit()


    def BuyDebtProductWithStorge(self, ID, name, quantity, price, type_, required, total_quantity, buying_price, debt, 
                                name_of_debt_supplier, productSatuts, status, note, WhenTime, request_date):
        self.c.execute("""INSERT INTO DebtBuyedTable 
            (storge_ID_, product_name, product_quantity, product_price, product_type, 
            product_required, product_supplier, product_total_quantity, buying_price, 
            Debt, productSatuts, status, note, datetime, request_date) 
            VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (
                ID, name, quantity, price, type_,
                required, name_of_debt_supplier, total_quantity, buying_price,
                debt, productSatuts, status, note,
                WhenTime, request_date
            )
        )
        self.db.commit()

    def UpdateDebtIntoWhenPay(self,ent,ID):
        self.c.execute("UPDATE DebtBuyedTable SET ")
    def GetDebtByID(self,ID):
        self.c.execute("SELECT * FROM DebtBuyedTable WHERE buy_ID=?",(ID,))
        return self.c.fetchone()
    def GetDebtForm(self):
        self.c.execute("""SELECT * FROM DebtBuyedTable""")
        return self.c.fetchall()
    def ReaideWhereDebtAre(self):
        self.c.execute("SELECT product_name,productSatuts,status FROM DebtBuyedTable WHERE productSatuts='دين' ")
        return self.c.fetchall()
    def ReaideWhereDebtAreChecked(self):
        self.c.execute("SELECT buy_ID,product_name,product_total_quantity,status,product_supplier,buying_price ,product_price,product_type FROM DebtBuyedTable WHERE status in ('نفاذ قريب/دين','نفاذ قريب','نفذ') ")
        return self.c.fetchall()
    def ReaideDebtProductForInsert(self,ID):
        self.c.execute("SELECT buy_ID,product_name,product_total_quantity,status,product_supplier,buying_price ,product_price,product_type FROM DebtBuyedTable WHERE buy_ID=?",(ID,))
        return self.c.fetchone()
    # ========================================
    # هنا للبيع
    def InsertDataToSell(self,ID):
        self.c.execute("SELECT buy_ID,product_name,product_total_quantity,status,product_supplier,buying_price ,product_price,product_type FROM DebtBuyedTable WHERE buy_ID=?",(ID,))
        return self.c.fetchone()
    def UpdateQuantity(self,ID,price,quantity,date):
        # هاذي داله عشان نحسب قيمه حقت الكمية المخزنة ونضيف كمية جديدة للمنتج ونحفظها في قيمه حقت الكمية المخزنة
        data = pd.read_sql("SELECT product_total_quantity FROM DebtBuyedTable WHERE buy_ID=?", 
                       self.db, params=(ID,))
        current_value = data["product_total_quantity"].iloc[0]
        finalMathed = float(current_value) + float(quantity)

        

        self.c.execute("UPDATE DebtBuyedTable SET product_quantity=?,product_total_quantity=? ,product_price=?,datetime=? WHERE buy_ID=?",(finalMathed,finalMathed,price,date,ID))
        self.db.commit()
    def AddSellHistoryIntoSellManger(self,ID):
        self.c.execute("""SELECT buy_ID, product_name, product_total_quantity, status, product_supplier,
                       buying_price, product_price, product_type, storage_name FROM DebtBuyedTable WHERE buy_ID=?""", (ID,))
        return self.c.fetchone()
    def close_db(self):
        self.c.close()
        self.db.close()


class storge_table:
    def __init__(self):
        data = DataBaseOfStorge()
        self.db = data.db
        self.c = data.c
        self.now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        self.c.execute("""
            CREATE TABLE IF NOT EXISTS storge_product_fields (
                storge_ID INTEGER PRIMARY KEY AUTOINCREMENT,
                STORGE_NAME TEXT,
                STORGE_LOCATION TEXT,
                STORGE_BOSS TEXT,
                STORGE_NOTE TEXT,
                STORGE_WHEN_CREATED TEXT,
                INPUT TEXT,
                OUTPUT TEXT,
                ALL_TOTAL_QUANTITY REAL,
                ALL_PRICE REAL,
                ALL_PURCHASE REAL,
                ALL_SELLING REAL,
                ALERT TEXT
                

            )
            """)
        self.db.commit()
    def add_the_storge(self,storge_name,storge_location,boss,note):
        self.c.execute("""INSERT INTO storge_product_fields(
            STORGE_NAME,
            STORGE_LOCATION,
            STORGE_WHEN_CREATED,
            STORGE_BOSS,
            STORGE_NOTE
            
        )VALUES(?,?,?,?,?)""",(storge_name,storge_location,self.now,boss,note))
        self.db.commit()
    def reaid_the_data_in_storge(self):
        self.c.execute("SELECT * FROM storge_product_fields")
        return self.c.fetchall()
    
    def reaid_the_data_in_storge_With_ID(self,pid):
        self.c.execute("SELECT * FROM storge_product_fields WHERE storge_ID=?",(pid,))
        return self.c.fetchall()
    def insert_into_combobox(self):
        self.c.execute("SELECT STORGE_NAME ,storge_ID  FROM storge_product_fields")
        return self.c.fetchall()
    def editStorgeData(self,ID,NameEdit,LocationEdit,BossEdit,NoteEdit):
        self.c.execute("UPDATE storge_product_fields SET STORGE_NAME=? ,STORGE_LOCATION=? ,STORGE_BOSS=?,STORGE_NOTE=? WHERE storge_ID=?",(NameEdit,LocationEdit,BossEdit,NoteEdit,ID))
        self.db.commit()
    def deleteStorgeData(self,ID):
        self.c.execute("DELETE FROM storge_product_fields WHERE storge_ID=?", (ID,))
        self.db.commit()

    def close(self):
        self.c.close()
        self.db.close()


class cheek_product:
    def __init__(self):
        data = DataBaseOfStorge()
        self.db = data.db
        self.c = data.c
        # self.db = sqlite3.connect("Product_Table_Fields.db")
        # self.c = self.db.cursor()
        # self.materials = materials_manage_add_tables(self.db, self.c)
        # self.debt_buyed = DebtBuyedManger(self.db, self.c)
        # self.debtC = self.debt_buyed.c
        # self.debtDB = self.debt_buyed.db
    def checkAll(self):
        self.check_product()
        self.checkSatuts()
        self.checkDebt()
        self.checkDebtWithOutDebt()
        self.checkSatutsDebt()
    def check_product(self):
        

        # تحديث المنتجات المنتهية
        self.c.execute("""
            UPDATE Product_Table_Fields
            SET product_status = 'نفذ'
            WHERE product_total_quantity <= 0
        """)

        # تحديث المنتجات القريبة من النفاذ
        self.c.execute("""
            UPDATE Product_Table_Fields
            SET product_status = 'نفاذ قريب'
            WHERE product_total_quantity > 0
            AND product_total_quantity <= product_required
        """)

        # تحديث المنتجات المتوفرة
        self.c.execute("""
            UPDATE Product_Table_Fields
            SET product_status = 'متوفر'
            WHERE product_total_quantity > product_required
        """)

        self.db.commit()

    def checkSatuts(self):
        self.c.execute("SELECT Product_ID, product_datatime, product_status FROM Product_Table_Fields")
        rows = self.c.fetchall()

        for row in rows:
            product_id, db_time_str, status = row
            db_time = datetime.strptime(db_time_str, "%Y-%m-%d %H:%M:%S")
            current_time = datetime.now()

            if db_time <= current_time and status == "متوقف":
                self.c.execute("UPDATE Product_Table_Fields SET product_status='متوفر' WHERE Product_ID=?", (product_id,))


        self.db.commit()

    def checkDebt(self):
        # تحديث المنتجات المنتهية
        self.c.execute("""
            UPDATE DebtBuyedTable
            SET status = 'نفذ'
            WHERE product_total_quantity <= 0
        """)

        # تحديث المنتجات القريبة من النفاذ
        self.c.execute("""
            UPDATE DebtBuyedTable
            SET status = 'نفاذ قريب/دين'
            WHERE product_total_quantity > 0
            AND product_total_quantity <= product_required
        """)

        # تحديث المنتجات المتوفرة
        self.c.execute("""
            UPDATE DebtBuyedTable
            SET status = 'متوفر/دين'
            WHERE product_total_quantity > product_required
        """)

        self.c.execute("""
            UPDATE DebtBuyedTable
            SET status = 'متوفر/دين'
            WHERE Debt <= 0
        """)
        self.db.commit()
    def checkDebtWithOutDebt(self):
        self.c.execute("SELECT buy_ID,debt,product_total_quantity,product_required FROM DebtBuyedTable")
        rows = self.c.fetchall()
        for row in rows:
            buy_ID, debt, total_quantity, required = row
            if debt != 0:
                return
            if total_quantity <= 0:
                status = 'نفذ'
            elif total_quantity <= required:
                status = 'نفاذ قريب'
            else:
                status = 'متوفر'
            

            self.c.execute("""
                UPDATE DebtBuyedTable
                SET status = ?
                WHERE buy_ID = ?
            """, (status, buy_ID))
            self.c.commit()

    def checkSatutsDebt(self):
        self.c.execute("SELECT buy_ID, datetime, status FROM DebtBuyedTable")
        rows = self.c.fetchall()

        for row in rows:
            product_id, db_time_str, status = row
            db_time = datetime.strptime(db_time_str, "%Y-%m-%d %H:%M:%S")
            current_time = datetime.now()

            if db_time <= current_time and status == "متوقف":
                self.c.execute("UPDATE DebtBuyedTable SET status='متوفر' WHERE buy_ID=?", (product_id,))
            elif db_time <= current_time and status == "متوقف/دين":
                self.c.execute("UPDATE DebtBuyedTable SET status='متوفر/دين' WHERE buy_ID=?", (product_id,))

        self.db.commit()

    def close(self):
        self.db.close()       