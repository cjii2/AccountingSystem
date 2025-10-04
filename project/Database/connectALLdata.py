# هنا اتصال بكل قواعد بيانات المشروع
import sqlite3

from .storge_all_data.materials import materials_manage_add_tables
from .storge_all_data.SellManger import payments
from .storge_all_data.DebtBuyedManger import DebtBuyedManger
from .storge_all_data.cheek_product import cheek_product

class connectALLdata:
    def __init__(self):
        self.db = sqlite3.connect("Product_Table_Fields.db",timeout=10,check_same_thread=False)
        self.c = self.db.cursor()
        self.materials = materials_manage_add_tables(db=self.db, c=self.c)
        self.sell = payments(db=self.db, c=self.c)
        self.debt_buyed = DebtBuyedManger(self.db, self.c)
        self.cheek = cheek_product(db=self.db, c=self.c)

        self.db.commit()


        # self.debtC = self.debt_buyed.c
        # self.debtDB = self.debt_buyed.db
