from project.Database.storge_all_data.DataBaseOfStorge import storge_table
from tkinter import messagebox
class deleteStorge:
    def __init__(self):
        self.db = storge_table()

    def deleteStorgeDef(self,ID):
        if ID == "":
            messagebox.showerror("Error", "Please Enter The Storge ID")
        if messagebox.askyesno("حذف","هل تريد حذف المخزن")==True:
            self.db.deleteStorgeData(ID)
            try:
                c = self.db.c
                db = self.db.db

                c.execute("UPDATE storge_product_fields SET STORGE_NAME='فارغ' WHERE storge_ID=? ",(ID,))
                db.commit()
                messagebox.showinfo("نجح","تم الحذف بنجاح")
            except Exception as e:
                print(e)
                messagebox.showerror("خطأ","حدث خطأ ما")


            