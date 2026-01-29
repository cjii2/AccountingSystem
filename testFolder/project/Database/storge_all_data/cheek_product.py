# from .materials import materials_manage_add_tables
# from .DebtBuyedManger import DebtBuyedManger
from datetime import datetime
import sqlite3
from tkinter import messagebox
class cheek_product:
    def __init__(self, db=None, c=None):
        if db and c:
            # جاي من connectALLdata
            self.db = db
            self.c = c
        else:
            # لو انشأت الكلاس لحاله
            self.db = sqlite3.connect("Product_Table_Fields.db",timeout=10,check_same_thread=False)
            self.c = self.db.cursor()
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
        try:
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
        except sqlite3.OperationalError as e:
            print("Error in check_product:", e)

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