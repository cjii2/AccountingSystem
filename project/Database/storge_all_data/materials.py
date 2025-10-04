import sqlite3
from datetime import datetime
import pandas as pd
from tkinter import messagebox
class materials_manage_add_tables:
    def __init__(self, db=None, c=None):
        if db and c:
            # جاي من connectALLdata
            self.db = db
            self.c = c
        else:
            # لو انشأت الكلاس لحاله
            self.db = sqlite3.connect("Product_Table_Fields.db")
            self.c = self.db.cursor()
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
    def AddDebtBuy(self,
                                 name, quantity,total_quantity, price, status, type_,
                                 required, supplier, request_date,
                                 note,datatime,buying_price,stoarge_ID,howManyMonth,statusforraiding):
        self.c.execute("""
        INSERT INTO Product_Table_Fields (
            storge_ID_, product_name, product_quantity,product_total_quantity, product_price, product_status,
            product_type, product_required, product_supplier, product_request_date ,product_notes ,product_datatime ,buying_price,howManyMonth,productStatusForRaiding
        ) VALUES (?,?, ?, ?, ?, ?, ?, ?, ?, ?,?,?,?,?,?)
        """, (stoarge_ID,name, quantity, total_quantity, price, status, type_, required, supplier, request_date, note, datatime,buying_price,howManyMonth,statusforraiding))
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

    def ReaidProductToPending(self):
        self.c.execute("""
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

        """)
        
        result = self.c.fetchall()
        return result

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

