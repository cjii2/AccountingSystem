# create_unified_db.py - إنشاء قاعدة بيانات موحدة مع ربط IDs
# #UnifiedDatabase - قاعدة بيانات واحدة تحتوي على جميع الجداول مع Foreign Keys

import sqlite3

def create_unified_database(db_name="unified_accounting.db"):
    """
    #CreateUnifiedDB - إنشاء قاعدة بيانات موحدة مع جميع الجداول والروابط
    """
    db = sqlite3.connect(db_name)
    cursor = db.cursor()

    # #EmployeeTable - جدول الموظفين
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Employee_Table_Fields (
    Employee_ID INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT,
    phone_number TEXT,
    email TEXT UNIQUE,
    address TEXT,
    gender TEXT,
    birth_date TEXT,
    salary REAL,
    hire_date TEXT,
    department TEXT,
    position TEXT,
    employee_status TEXT,
    emergency_contact TEXT,
    created_at TEXT,
    updated_at TEXT
    )
    """)

    # #ProductTable - جدول المنتجات
    cursor.execute("""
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
    productStatusForRaiding TEXT
    )
    """)

    # #SupplierTable - جدول الموردين
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Supplier_Table_Fields (
    Supplier_ID INTEGER PRIMARY KEY AUTOINCREMENT,
    supplier_name TEXT,
    supplier_phone TEXT,
    supplier_email TEXT
    )
    """)

    # #SalesTable - جدول المبيعات مع ربط IDs
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Sales_Table_Fields (
    Sale_ID INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id INTEGER,  -- #ForeignKeyProduct
    employee_id INTEGER, -- #ForeignKeyEmployee
    sale_product_name TEXT,
    sale_product_price REAL,
    sale_product_quantity INTEGER,
    sale_datatime TEXT,
    FOREIGN KEY (product_id) REFERENCES Product_Table_Fields(Product_ID),
    FOREIGN KEY (employee_id) REFERENCES Employee_Table_Fields(Employee_ID)
    )
    """)

    # #DepositTable - جدول الودائع مع ربط ID الموظف
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Deposit_Table_Fields (
    Deposit_ID INTEGER PRIMARY KEY AUTOINCREMENT,
    employee_id INTEGER, -- #ForeignKeyEmployee
    deposit_amount REAL,
    deposit_date TEXT,
    deposit_note TEXT,
    FOREIGN KEY (employee_id) REFERENCES Employee_Table_Fields(Employee_ID)
    )
    """)

    # #PurchaseOrdersTable - جدول الطلبات مع ربط IDs
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Purchase_Orders_Table_Fields (
    Order_ID INTEGER PRIMARY KEY AUTOINCREMENT,
    supplier_id INTEGER, -- #ForeignKeySupplier
    product_id INTEGER,  -- #ForeignKeyProduct
    supplier_name TEXT,
    product_name TEXT,
    quantity INTEGER,
    total_cost REAL,
    purchase_date TEXT,
    FOREIGN KEY (supplier_id) REFERENCES Supplier_Table_Fields(Supplier_ID),
    FOREIGN KEY (product_id) REFERENCES Product_Table_Fields(Product_ID)
    )
    """)

    # #ExpenseTable - جدول المصروفات مع ربط ID الموظف
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Expense_Table_Fields (
    Expense_ID INTEGER PRIMARY KEY AUTOINCREMENT,
    employee_id INTEGER, -- #ForeignKeyEmployee
    expense_type TEXT,
    expense_amount REAL,
    expense_date TEXT,
    note TEXT,
    FOREIGN KEY (employee_id) REFERENCES Employee_Table_Fields(Employee_ID)
    )
    """)

    db.commit()
    db.close()
    print("#UnifiedDatabaseCreated - تم إنشاء قاعدة البيانات الموحدة بنجاح")

if __name__ == "__main__":
    create_unified_database()