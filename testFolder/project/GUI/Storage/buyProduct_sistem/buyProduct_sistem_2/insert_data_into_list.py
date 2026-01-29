from .....Database.storge_all_data.DataBaseOfStorge import materials_manage_add_tables
from customtkinter import CTkLabel ,CTkButton
from tkinter import ttk,messagebox
from .edit_buyed_product import edit_buyed_product
from project.Database.storge_all_data.cheek_product import cheek_product
class insert_data_into_list:
    def __init__(self,scroll_buy_frame,Main_frame):
        self.check = cheek_product()
        self.check.checkAll()
        self.main_frame=Main_frame
        self.db = materials_manage_add_tables()
        self.frame=scroll_buy_frame
        self.edit_windows = edit_buyed_product(Main_frame)
        self.insert_data()
    
    def insert_data(self):
        data = self.db.raied_stoping_data()
        CTkLabel(self.frame ,text="اسم منتج",font=("Arial",15)).grid(row=0,column=0)
        CTkLabel(self.frame ,text="الكميه متوفره",font=("Arial",15)).grid(row=0,column=1)
        CTkLabel(self.frame ,text="سعر المنتج",font=("Arial",15)).grid(row=0,column=2)
        CTkLabel(self.frame ,text="سعر شراء",font=("Arial",15)).grid(row=0,column=3)
        CTkLabel(self.frame ,text="حالة منتج",font=("Arial",15)).grid(row=0,column=4)
        CTkLabel(self.frame ,text="نوع منتج",font=("Arial",15)).grid(row=0,column=5)
        CTkLabel(self.frame ,text="الحد الادنى",font=("Arial",15)).grid(row=0,column=6)
        CTkLabel(self.frame ,text="المورد",font=("Arial",15)).grid(row=0,column=7)
        CTkLabel(self.frame ,text="تاريخ طلب",font=("Arial",15)).grid(row=0,column=8)
        # CTkButton(self.frame,text="تحديث" ,width=100,height=30,border_width=2,command=self.update_status).grid(row=0,column=9,padx=(0,10),pady=10)
        ttk.Separator(self.frame, orient='horizontal').grid(row=1,column=0 ,columnspan=16 ,sticky='ew',pady=10)

        for i,datas in enumerate(data,start=0):
            row_ = i+2
            CTkLabel(self.frame ,text=datas[1],font=("Arial",13)).grid(row=row_,column=0,pady=10)
            CTkLabel(self.frame ,text=datas[11],font=("Arial",13)).grid(row=row_,column=1,pady=10)
            CTkLabel(self.frame ,text=datas[3],font=("Arial",13)).grid(row=row_,column=2,pady=10)
            CTkLabel(self.frame ,text=datas[13],font=("Arial",13)).grid(row=row_,column=3,pady=10)
            CTkLabel(self.frame ,text=datas[4],font=("Arial",13)).grid(row=row_,column=4,pady=10)
            CTkLabel(self.frame ,text=datas[5],font=("Arial",13)).grid(row=row_,column=5,pady=10)
            CTkLabel(self.frame ,text=datas[6],font=("Arial",13)).grid(row=row_,column=6,pady=10)
            CTkLabel(self.frame ,text=datas[7],font=("Arial",13)).grid(row=row_,column=7,pady=10)
            CTkLabel(self.frame ,text=datas[10],font=("Arial",13)).grid(row=row_,column=8,pady=10)

            CTkButton(self.frame,text="حذف",fg_color="#ff0000",hover_color="#cc0000",text_color="black",width=100,height=30,corner_radius=20,command=lambda ID=datas[0]:self.delete_product(ID)).grid(row=row_,column=9,padx=(0,10),pady=10)
            CTkButton(self.frame,text="تعديل",fg_color="#FF9800",hover_color="#F57C00",text_color="black",width=100,height=30,corner_radius=20,command=lambda ID=datas[0]:self.edit_window(ID)).grid(row=row_,column=10,padx=(0,10),pady=10)

    def delete_product(self,ID):
        if messagebox.askyesno("تأكيد","هل تريد حذف هذا المنتج") == False:
            return
        self.db.delete_product(ID)
        self.ree()
    def edit_window(self,ID):
        self.edit_windows.show_edit_window(product_data=ID)
    def ree(self):
        for child in self.frame.winfo_children():
            child.destroy()
        self.insert_data()
    
                