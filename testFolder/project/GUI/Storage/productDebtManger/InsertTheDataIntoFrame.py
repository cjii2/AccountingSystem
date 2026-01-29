# from project.Database.storge_all_data.materials import materials_manage_add_tables
# from project.Database.storge_all_data.DebtBuyedManger import DebtBuyedManger

# class MaterialsManage:
#     def __init__(self):
#         self.materials = materials_manage_add_tables()
#         self.DebtBuyed=DebtBuyedManger()
#         # c = self.materials.c
#         # db = self.materials.db
#         # c.execute("SELECT * FROM Product_Table_Fields WHERE product_status IN ('دين','متوقف/دين')")
#         # self.row = c.fetchall()

#     def ShowDebtProductThatsNotCompalted(self):
#         c = self.materials.c
#         db = self.materials.db
#         c.execute("SELECT * FROM Product_Table_Fields WHERE productStatusForRaiding ='دين' ")
#         db.commit()
#         rows = c.fetchall() 
#         # print(rows)
#         print("work")  # تجيب كل النتائج

#         for row in rows:      # لوب على كل نتيجة
#             self.DebtBuyed.InsertDebtIntoDB(
#                 ID=row[0],
#                 name=row[1], 
#                 quantity=row[2],
#                 price=row[3],
#                 type_=row[5], 
#                 required=row[6], 
#                 supplier=row[7], 
#                 total_quantity=row[11],
#                 buying_price=row[13],
#                 debt=row[16], 
#                 name_of_debt_supplier=row[7],
#                 productSatuts=row[4]
#             )

