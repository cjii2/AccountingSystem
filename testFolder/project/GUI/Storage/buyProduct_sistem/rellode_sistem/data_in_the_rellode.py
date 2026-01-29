# هنا بيانات بحيث نضيف منتج الى حقول وصلت وصلت ملف اساسي هو
# Rellode_product


from .....Database.storge_all_data.DataBaseOfStorge import materials_manage_add_tables
from customtkinter import CTkLabel ,CTkButton
from tkinter import ttk,messagebox
from datetime import datetime
from .....Database.storge_all_data.cheek_product import cheek_product
from .LiveMathForRellode import LiveMath
from .LiveMathForRellodeDebt import LiveMathDebt
from project.Database.storge_all_data.DataBaseOfStorge import DebtBuyedManger
class rellode_product_data_to_database:
    def __init__(self,scroll_frame,quantity_entry,price_entry,datetime_entry,show_frame,name_entry,update_show_scroll_frame):
        self.check = cheek_product()
        self.check.checkAll()
        self.db = materials_manage_add_tables()
        self.debtdb = DebtBuyedManger()
        self.scroll_frame = scroll_frame
        self.show_frame = show_frame

        self.update_show_scroll_frame = update_show_scroll_frame
        self.quantity_entry = quantity_entry
        self.price_entry = price_entry
        self.datetime_entry=datetime_entry
        self.name_entry=name_entry


        self.save_btn = CTkButton(self.show_frame, text="حفظ",fg_color="#32CD32",hover_color="dark green",text_color="black",font=("Arial",16),command=self.warn)
        self.save_btn.grid(row=2, column=4, padx=5, pady=10, sticky="e")
        
        self.now = datetime.now()


    def Database(self):
        data=self.db.raied_data_limit()
        debtData = self.debtdb.ReaideWhereDebtAreChecked()
        CTkLabel(self.scroll_frame,text="اسم منتج",width=10,height=10,font=("Arial", 16)).grid(row=0,column=0)
        CTkLabel(self.scroll_frame,text="الكمية",width=10,height=10,font=("Arial", 16)).grid(row=0,column=1)
        CTkLabel(self.scroll_frame,text="حاله",width=10,height=10,font=("Arial", 16)).grid(row=0,column=2)
        CTkLabel(self.scroll_frame,text="المورد",width=10,height=10,font=("Arial", 16)).grid(row=0,column=3)
        CTkLabel(self.scroll_frame,text="سعر شراء",width=10,height=10,font=("Arial", 16)).grid(row=0,column=4)
        ttk.Separator(self.scroll_frame,orient='horizontal').grid(columnspan=6,row=1,pady=5,sticky="ew")

        for i ,self.datas in enumerate(data,start=0):
            row_ = i+2
            
            CTkLabel(self.scroll_frame,text=self.datas[1],width=10,height=10).grid(row=row_,column=0,pady=5)
            CTkLabel(self.scroll_frame,text=self.datas[11],width=10,height=10).grid(row=row_,column=1,pady=5)
            CTkLabel(self.scroll_frame,text=self.datas[4],width=10,height=10).grid(row=row_,column=2,pady=5)
            CTkLabel(self.scroll_frame,text=self.datas[7],width=10,height=10).grid(row=row_,column=3,pady=5)
            CTkLabel(self.scroll_frame,text=self.datas[13],width=10,height=10).grid(row=row_,column=4,pady=5)

            insert_btn = CTkButton(self.scroll_frame,width=50,height=5,text="اضافه",text_color="black",font=("Arial", 16),fg_color="#32CD32",hover_color="dark green",command=lambda pid=self.datas[0]:self.insert_data_into_labels(pid))
            insert_btn.grid(row=row_,column=5,padx=20,pady=5)

        for i,debtDatas in enumerate(debtData,start=0):
            row2_=3+i
            CTkLabel(self.scroll_frame,text=debtDatas[1],width=10,height=10).grid(row=row2_,column=0,pady=5)
            CTkLabel(self.scroll_frame,text=debtDatas[2],width=10,height=10).grid(row=row2_,column=1,pady=5)
            CTkLabel(self.scroll_frame,text=debtDatas[3],width=10,height=10).grid(row=row2_,column=2,pady=5)
            CTkLabel(self.scroll_frame,text=debtDatas[4],width=10,height=10).grid(row=row2_,column=3,pady=5)
            CTkLabel(self.scroll_frame,text=debtDatas[5],width=10,height=10).grid(row=row2_,column=4,pady=5)
            insert_btn = CTkButton(self.scroll_frame,width=50,height=5,text="اضافه",text_color="black",font=("Arial", 16),fg_color="#32CD32",hover_color="dark green",command=lambda pid=debtDatas[0]:self.DebtProductInsert(pid))
            insert_btn.grid(row=row2_,column=5,padx=20,pady=5)

    
    def insert_data_into_labels(self,pid):
        # للمنتج يلي م عليه دين
        self.pid = pid
        self.save_btn.configure(command=self.save_data)
        data = self.db.get_product_by_id(self.pid)
        self.liveMathForNormalRellode()
        self.name_entry.delete(0,"end")
        self.quantity_entry.delete(0,"end")
        self.price_entry.delete(0,"end")
        self.datetime_entry.delete(0,"end")

        self.name_entry.insert("end",data[1])
        self.quantity_entry.insert("end",0)
        self.price_entry.insert("end",data[13])
        self.datetime_entry.insert("end",self.now.strftime("%Y-%m-%d %H:%M:%S"))
    def DebtProductInsert(self,ID):
        self.IDdebt = ID
        self.save_btn.configure(command=self.save_data_debt)
        self.Data = self.debtdb.ReaideDebtProductForInsert(ID=self.IDdebt)
        if self.Data:
            self.liveMathForDebtRellode()
            self.name_entry.delete(0,"end")
            self.quantity_entry.delete(0,"end")
            self.price_entry.delete(0,"end")
            self.datetime_entry.delete(0,"end")

            self.name_entry.insert(0,self.Data[1])
            self.quantity_entry.insert(0,0)
            self.price_entry.insert(0,self.Data[5])
            self.datetime_entry.insert(0,self.now.strftime("%Y-%m-%d %H:%M:%S"))
        else:
            messagebox.showwarning(title="تحذير",message="هذا المنتج غير موجود في قاعدة البيانات")
            
        # self.name_entry.insert("end",Data[4])
    def liveMathForNormalRellode(self):
            
        self.LiveMath = LiveMath(show_frame=self.show_frame,
                                    ent1=self.quantity_entry,
                                    ent2=self.price_entry,
                                    ID=self.pid)
    def liveMathForDebtRellode(self):
        self.LiveMathdebt = LiveMathDebt(show_frame=self.show_frame,
                                    ent1=self.quantity_entry,
                                    ent2=self.price_entry,
                                    ID=self.IDdebt)
    def warn(self):
        messagebox.showerror("خطأ","لم يتم اختيار منتج")


    def save_data(self):
        try:
            if self.name_entry.get()=="" or self.quantity_entry.get()=="" or self.price_entry.get()=="":
                messagebox.showerror(title="خطأ",message="لا توجد قيمه مدخله")
                return

            elif not float(self.quantity_entry.get()):
                messagebox.showerror(title="خطأ",message="قيمه مدخله يجب ان تكون رقم")
                return
            elif not float(self.price_entry.get()):
                messagebox.showerror(title="خطأ",message="قيمه مدخله يجب ان تكون رقم")
                return
            
            
            self.db.rellode_data(ID=self.pid,
                                price=float(self.price_entry.get()),
                                quantity=float(self.quantity_entry.get()),
                                date=self.datetime_entry.get())
            self.update_show_scroll_frame()
            self.save_btn.configure(command=self.save_update_all)
            self.name_entry.delete(0,"end")
            self.quantity_entry.delete(0,"end")
            self.price_entry.delete(0,"end")
            self.datetime_entry.delete(0,"end")
        except ValueError as e:
            print(e)
            messagebox.showerror(title="خطأ",message=f"قيمه مدخله يجب ان تكون رقم\n{e}")
            
    def save_data_debt(self):
        try:
            if self.name_entry.get()=="" or self.quantity_entry.get()=="" or self.price_entry.get()=="":
                messagebox.showerror(title="خطأ",message="لا توجد قيمه مدخله")
                return
            elif not float(self.quantity_entry.get()):
                messagebox.showerror(title="خطأ",message="كميه مدخله يجب ان تكون رقم")
                return
            elif not float(self.price_entry.get()):
                messagebox.showerror(title="خطأ",message="سعر مدخل يجب ان تكون رقم")
                return

            self.debtdb.UpdateQuantity(ID=self.IDdebt,
                                        price=float(self.price_entry.get()),
                                        quantity=float(self.quantity_entry.get()),
                                        date=self.datetime_entry.get())
            self.update_show_scroll_frame()
            self.save_btn.configure(command=self.save_update_all)
            self.name_entry.delete(0,"end")
            self.quantity_entry.delete(0,"end")
            self.price_entry.delete(0,"end")
            self.datetime_entry.delete(0,"end")
        except ValueError as e:
            print(e)
            messagebox.showerror(title="خطأ",message=f"قيمه مدخله يجب ان تكون رقم\n{e}")    
            