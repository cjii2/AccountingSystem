# test_connect_all.py - ملف اختبار لـ ConnectAllIDS
# #TestConnectAllIDS - اختبار وظائف ربط قواعد البيانات
# #ExampleUsage - أمثلة على استخدام الفئة

from Database.ConnectAllIDS import ConnectAllIDS

def test_connect_all_ids():
    """
    #TestConnectAllIDS - اختبار الفئة الرئيسية
    """
    # إنشاء اتصال بجميع قواعد البيانات
    db = ConnectAllIDS()

    try:
        # الحصول على ملخص قواعد البيانات
        summary = db.get_database_summary()
        print("#DatabaseSummary - ملخص قواعد البيانات:")
        for key, value in summary.items():
            print(f"  {key}: {value} سجل")

        # ترتيب الموظفين حسب الاسم
        print("\n#SortEmployees - ترتيب الموظفين حسب الاسم:")
        employees = db.sort_data('employees', 'full_name', 'ASC')
        for emp in employees[:3]:  # أول 3 موظفين
            print(f"  ID: {emp[0]}, الاسم: {emp[1]}")

        # البحث في المنتجات
        print("\n#SearchProducts - البحث في المنتجات:")
        products = db.search_data('products', 'منتج')  # بحث عن كلمة "منتج"
        for prod in products[:3]:  # أول 3 منتجات
            print(f"  ID: {prod[0]}, الاسم: {prod[1]}, السعر: {prod[3]}")

        # ترتيب المبيعات حسب التاريخ
        print("\n#SortSales - ترتيب المبيعات حسب التاريخ:")
        sales = db.sort_data('sales', 'sale_datatime', 'DESC')
        for sale in sales[:3]:  # أحدث 3 مبيعات
            print(f"  ID: {sale[0]}, المنتج: {sale[1]}, الكمية: {sale[3]}, التاريخ: {sale[4]}")

        # البحث في الموردين
        print("\n#SearchSuppliers - البحث في الموردين:")
        suppliers = db.search_data('suppliers', 'مورد')
        for supp in suppliers[:3]:
            print(f"  ID: {supp[0]}, الاسم: {supp[1]}, الهاتف: {supp[2]}")

        print("\n#TestCompleted - تم الانتهاء من الاختبار بنجاح!")

    except Exception as e:
        print(f"#Error - خطأ في الاختبار: {e}")

    finally:
        # إغلاق جميع الاتصالات
        db.close_all_connections()

if __name__ == "__main__":
    test_connect_all_ids()