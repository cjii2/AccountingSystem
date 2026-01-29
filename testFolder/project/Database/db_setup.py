import sqlite3

class DatabaseSetup:
    # #DatabaseSetup - فئة لإعداد قواعد البيانات مع ربط IDs
    # #ForeignKeys - استخدام foreign keys لربط IDs بين الجداول لتجنب التكرار

    def __init__(self):
        # #Initialize - تهيئة الفئة
        pass

    def sales_table(self, sales_db_name="Sales_Table_Fields.db"):
        # #SalesTable - جدول المبيعات مع ربط ID المنتج
        self.db = sqlite3.connect(sales_db_name)
        self.c = self.db.cursor()

        self.c.execute("""
        CREATE TABLE IF NOT EXISTS Sales_Table_Fields (
        Sale_ID INTEGER PRIMARY KEY AUTOINCREMENT,
        product_id INTEGER,  -- #ForeignKeyProduct - ربط بـ ID المنتج
        employee_id INTEGER, -- #ForeignKeyEmployee - ربط بـ ID الموظف
        sale_product_name TEXT,
        sale_product_price REAL,
        sale_product_quantity INTEGER,
        sale_datatime TEXT,
        FOREIGN KEY (product_id) REFERENCES Product_Table_Fields(Product_ID),
        FOREIGN KEY (employee_id) REFERENCES Employee_Table_Fields(Employee_ID)
            )
            """)
        self.db.commit()

    def deposit_table(self, deposit_db_name="Deposit_Table_Fields.db"):
        # #DepositTable - جدول الودائع مع ربط ID الموظف
        self.db = sqlite3.connect(deposit_db_name)
        self.c = self.db.cursor()

        self.c.execute("""
        CREATE TABLE IF NOT EXISTS Deposit_Table_Fields (
        Deposit_ID INTEGER PRIMARY KEY AUTOINCREMENT,
        employee_id INTEGER, -- #ForeignKeyEmployee - ربط بـ ID الموظف
        deposit_amount REAL,
        deposit_date TEXT,
        deposit_note TEXT,
        FOREIGN KEY (employee_id) REFERENCES Employee_Table_Fields(Employee_ID)
            )
            """)
        self.db.commit()

    def supplier_table(self, supplier_db_name="Supplier_Table_Fields.db"):
        # #SupplierTable - جدول الموردين
        self.db = sqlite3.connect(supplier_db_name)
        self.c = self.db.cursor()

        self.c.execute("""
        CREATE TABLE IF NOT EXISTS Supplier_Table_Fields (
        Supplier_ID INTEGER PRIMARY KEY AUTOINCREMENT,
        supplier_name TEXT,
        supplier_phone TEXT,
        supplier_email TEXT
            )""")
        self.db.commit()

    def Purchase_Orders_table(self, purchase_orders_db_name="Purchase_Orders_Table_Fields.db"):
        # #PurchaseOrdersTable - جدول الطلبات مع ربط IDs
        self.db = sqlite3.connect(purchase_orders_db_name)
        self.c = self.db.cursor()

        self.c.execute("""
        CREATE TABLE IF NOT EXISTS Purchase_Orders_Table_Fields (
        Order_ID INTEGER PRIMARY KEY AUTOINCREMENT,
        supplier_id INTEGER, -- #ForeignKeySupplier - ربط بـ ID المورد
        product_id INTEGER,  -- #ForeignKeyProduct - ربط بـ ID المنتج
        supplier_name TEXT,
        product_name TEXT,
        quantity INTEGER,
        total_cost REAL,
        purchase_date TEXT,
        FOREIGN KEY (supplier_id) REFERENCES Supplier_Table_Fields(Supplier_ID),
        FOREIGN KEY (product_id) REFERENCES Product_Table_Fields(Product_ID)
            )""")
        self.db.commit()

    def expense_table(self, expense_db_name="Expense_Table_Fields.db"):
        # #ExpenseTable - جدول المصروفات مع ربط ID الموظف
        self.db = sqlite3.connect(expense_db_name)

        self.c = self.db.cursor()
        self.c.execute("""
        CREATE TABLE IF NOT EXISTS Expense_Table_Fields (
        Expense_ID INTEGER PRIMARY KEY AUTOINCREMENT,
        employee_id INTEGER, -- #ForeignKeyEmployee - ربط بـ ID الموظف
        expense_type TEXT,
        expense_amount REAL,
        expense_date TEXT,
        note TEXT,
        FOREIGN KEY (employee_id) REFERENCES Employee_Table_Fields(Employee_ID)
            )""")
        self.db.commit()

    def create_all_tables(self):
        # #CreateAllTables - إنشاء جميع الجداول مع الروابط
        # هنا نقوم بإنشاء جداول إضافية إذا لم تكن موجودة
        self.employee_table()
        self.customer_table()
        self.product_table()
        self.sales_table()
        self.deposit_table()
        self.supplier_table()
        self.Purchase_Orders_table()
        self.expense_table()

    def close_connection(self):
        # #CloseConnection - إغلاق الاتصال
        self.db.close()

