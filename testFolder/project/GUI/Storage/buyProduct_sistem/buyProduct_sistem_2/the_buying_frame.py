# هنا شراء منتج عشان تشتري يعني وهنا برضو بسوي حسابه فوريه

from customtkinter import (
    CTkFrame,
    CTkScrollableFrame,
    CTkLabel,
    CTkEntry,
    CTkButton
)
from project.Database.storge_all_data.DataBaseOfStorge import materials_manage_add_tables
from project.Database.storge_all_data.DataBaseOfStorge import storge_table
from project.Database.storge_all_data.DataBaseOfStorge import DebtBuyedManger
from datetime import datetime
from tkinter import messagebox
from .insert_data_into_list import insert_data_into_list
from .insertDataIntoEntry import SetupMenuStorageForTheBuyingFrame



class show_buy_frame:
    def __init__(self, buying_frame):
        self.buying_frame = buying_frame
        self.show_buying_frame = None
        self.HowManyMonth=None
        
        self.db = materials_manage_add_tables()
        self.debtBuy = DebtBuyedManger()
        
        self.storage_table = storge_table()
        self.now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.datetime_comeing = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def show_buying(self):
        # الفريم الأساسي داخل buying_frame
        self.show_buying_frame = CTkFrame(self.buying_frame)
        self.show_buying_frame.pack(fill="both", expand=True)
        self.add_the_storge_id = SetupMenuStorageForTheBuyingFrame(frame=self.show_buying_frame,ent=self.insertDataIntoEntry)
        # ضبط الشبكة: صف العنوان ثم صف الإدخالات ثم صف الفريم القابل للسكرول
        self.show_buying_frame.grid_rowconfigure((0,1,2,3,4,5,6,7,8,9,10,11,12,13), weight=0)
        self.show_buying_frame.grid_rowconfigure(14,weight=1) #هاذا لل فريم سكرول فريم
        
        self.show_buying_frame.grid_columnconfigure((0,1), weight=1)

        # بناء العناصر
        self.label()
        self.entry()
        self.test_data()
        self.button()
        self.frames()

        

    def label(self):
        # عنوان أعلى النموذج
        label = CTkLabel(
            self.show_buying_frame,
            text="شراء منتج",
            font=("Arial", 25, "bold"),
            bg_color="gray20",
        )
        label.grid(row=0, column=0,columnspan=2, padx=10, pady=10, sticky="ew")
    def frames(self):
        self.scroll_buy_frame = CTkScrollableFrame(self.show_buying_frame)
        self.scroll_buy_frame.grid(row=14,column=0,columnspan=5,rowspan=2,padx=10,pady=10,sticky="nsew")
        self.scroll_buy_frame.grid_columnconfigure((0,1,2,3,4,5,6,7,8),weight=1)
        self.data_into_list = insert_data_into_list(self.scroll_buy_frame,Main_frame=self.show_buying_frame)

    def insertDataIntoEntry(self,ID):
        self.the_real_selected_ID =None
        
        data= self.storage_table.reaid_the_data_in_storge_With_ID(ID)
        for i,datas in enumerate(data):
            # self.ID_storage.clear()
            self.selected_storage2.delete(0,"end")
            self.selected_storage2.insert("end",datas[1])
            self.the_real_selected_ID = datas[0]
    
    def entry(self):
        #اسم المنتج
        CTkLabel(self.show_buying_frame,text="اسم المنتج",font=("Arial",15)).grid(row=1,column=0,sticky="w",padx=10)
        self.name_product = CTkEntry(self.show_buying_frame,font=("Arial",15),placeholder_text="اسم المنتج")
        self.name_product.grid(row=2,column=0,sticky="ew",padx=10)
        # كمية المنتج
        CTkLabel(self.show_buying_frame,text="كمية المنتج",font=("Arial",15)).grid(row=1,column=1,sticky="w",padx=10)
        self.product_quantity = CTkEntry(self.show_buying_frame,font=("Arial",15),placeholder_text="كمية المنتج")
        self.product_quantity.grid(row=2,column=1,sticky="ew" ,padx=10)
        # سعر منتج
        CTkLabel(self.show_buying_frame,text="سعر المنتج",font=("Arial",15)).grid(row=3,column=0,sticky="w",padx=10)
        self.product_price = CTkEntry(self.show_buying_frame,font=("Arial",15),placeholder_text="سعر المنتج")
        self.product_price.grid(row=4,column=0,sticky="ew" ,padx=10)

        CTkLabel(self.show_buying_frame,text="سعر شراء منتج",font=("Arial",15)).grid(row=3,column=1,sticky="w",padx=10)
        self.product_buying_price = CTkEntry(self.show_buying_frame,font=("Arial",15),placeholder_text="سعر شراء منتج")
        self.product_buying_price.grid(row=4,column=1,sticky="ew" ,padx=10)
        # نوع المنتج
        CTkLabel(self.show_buying_frame,text="نوع المنتج",font=("Arial",15)).grid(row=5,column=0,sticky="w",padx=10)
        self.product_type = CTkEntry(self.show_buying_frame,font=("Arial",15),placeholder_text="نوع منتج")
        self.product_type.grid(row=6,column=0,sticky="ew" ,padx=10)
        # الحد الادنى
        CTkLabel(self.show_buying_frame,text="الحد الادنى",font=("Arial",15)).grid(row=5,column=1,sticky="w",padx=10)
        self.product_requrid=CTkEntry(self.show_buying_frame,font=("Arial",15),placeholder_text="الحد الادنى")
        self.product_requrid.grid(row=6,column=1,sticky="ew",padx=10)
        # # مورد
        CTkLabel(self.show_buying_frame,text="مورد",font=("Arial",15)).grid(row=7,column=0,sticky="w",padx=10)
        self.product_supplier=CTkEntry(self.show_buying_frame,font=("Arial",15),placeholder_text="مورد")
        self.product_supplier.grid(row=8,column=0,sticky="ew",padx=10)

        CTkLabel(self.show_buying_frame,text="وصف",font=("Arial",15)).grid(row=7,column=1,sticky="w",padx=10)
        self.product_note=CTkEntry(self.show_buying_frame,font=("Arial",15),placeholder_text="اختياري")
        self.product_note.grid(row=8,column=1,sticky="ew",padx=10)
        

        CTkLabel(self.show_buying_frame, text="مخزون", font=("Arial", 12, "bold")).grid(row=9,column=0,sticky="w",padx=10)

        self.btn =CTkButton(self.show_buying_frame,text="اختر المخزن",width=50,font=("Arial", 12),fg_color="#3498db",command=self.add_the_storge_id.setup_frame)
        self.btn.grid(row=10, column=0,sticky="e",pady=10,padx=10)

        self.selected_storage2=CTkEntry(self.show_buying_frame,font=("Arial", 12))
        self.selected_storage2.grid(row=10, column=0, pady=10,sticky="ew",padx=70)

        CTkLabel(self.show_buying_frame,text="تاريخ قدوم منتج",font=("Arial",15)).grid(row=9,column=1,sticky="w",padx=10)
        self.datetime=CTkEntry(self.show_buying_frame,font=("Arial",14))
        self.datetime.insert(0,self.datetime_comeing)
        self.datetime.grid(row=10,column=1,sticky="ew",padx=10)

    def test_data(self):
        self.name_product.insert(0,"اسم منتج")
        self.product_quantity.insert(0,200)
        self.product_price.insert(0,20)
        self.product_buying_price.insert(0,10)
        self.product_requrid.insert(0,10)
        self.product_supplier.insert(0,"اسم مورد")
        self.product_type.insert(0,"نوع منتج")
        self.product_note.insert(0,"وصف")
    def save_data(self):
        if self.selected_storage2.get() =='' and self.HowManyMonth is None:
            self.db.saveDataWithOutStorge(name=self.name_product.get(),
                                            quantity=self.product_quantity.get(),
                                            total_quantity=self.product_quantity.get(),
                                            price=self.product_price.get(),
                                            buying_price=self.product_buying_price.get(),
                                            datetime=self.datetime.get(),
                                            status="متوقف",
                                            type_=self.product_type.get(),
                                            required=self.product_requrid.get(),
                                            supplier=self.product_supplier.get(),
                                            request_date=self.now,
                                            note=self.product_note.get()
                                            )
            return
            
        elif self.selected_storage2.get() =='' and self.HowManyMonth is not None:
                self.debtBuy.BuyDebtProduct(name=self.name_product.get(),
                    quantity=self.product_quantity.get(),
                    total_quantity=self.product_quantity.get(),
                    price=self.product_price.get(),
                    buying_price=self.product_buying_price.get(),
                    WhenTime=self.datetime.get(),
                    status="متوقف/دين",
                    productSatuts="دين",
                    type_=self.product_type.get(),
                    required=self.product_requrid.get(),
                    name_of_debt_supplier=self.product_supplier.get(),
                    request_date=self.now,
                    note=self.product_note.get(),
                    debt=self.HowManyMonth.get()
                    )
                return
                
        elif self.HowManyMonth is None:
            self.db.setup_manage_add_tables(name=self.name_product.get(),
                                            quantity=self.product_quantity.get(),
                                            total_quantity=self.product_quantity.get(),
                                            price=self.product_price.get(),
                                            buying_price=self.product_buying_price.get(),
                                            datetime=self.datetime.get(),
                                            status="متوقف",
                                            type_=self.product_type.get(),
                                            required=self.product_requrid.get(),
                                            supplier=self.product_supplier.get(),
                                            request_date=self.now,
                                            note=self.product_note.get(),
                                            stoarge_ID=self.the_real_selected_ID
                                            )
            return
            
        elif self.HowManyMonth is not None:
            self.debtBuy.BuyDebtProductWithStorge(
                    name=self.name_product.get(),
                    quantity=self.product_quantity.get(),
                    total_quantity=self.product_quantity.get(),
                    price=self.product_price.get(),
                    name_of_debt_supplier=self.product_supplier.get(),
                    buying_price=self.product_buying_price.get(),
                    WhenTime=self.datetime.get(),
                    status="متوقف/دين",
                    productSatuts="دين",
                    type_=self.product_type.get(),
                    required=self.product_requrid.get(),
                    request_date=self.now,
                    note=self.product_note.get(),
                    debt=self.HowManyMonth.get(),
                    ID=self.the_real_selected_ID
                    )
            return

    def validate_inputs(self):
        
        if not self.name_product.get().strip():
            messagebox.showerror("خطأ", "يرجى إدخال اسم المنتج")
            return False
        
        # التحقق من صحة الأرقام
        try:
            quantity = float(self.product_quantity.get())
            if quantity < 0:
                messagebox.showerror("خطأ", "الكمية يجب أن تكون إيجابية")
                return False
        except ValueError:
            messagebox.showerror("خطأ", "يرجى ادخال كمية بشكل صحيح")
            return False
        
        try:
            price = float(self.product_price.get())
            if price < 0:
                messagebox.showerror("خطأ", "السعر يجب أن يكون إيجابي")
                return False
        except ValueError:
            messagebox.showerror("خطأ", "يرجى ادخال سعر بشكل صحيح")
            return False    
        
        try:
            buying_price = float(self.product_buying_price.get())
            if buying_price < 0:
                messagebox.showerror("خطأ", "سعر الشراء يجب أن يكون إيجابي")
                return False
        except ValueError:
            messagebox.showerror("خطأ", "سعر شراء يجب ان يكون رقم")
            return False


        
        if not self.product_type.get().strip():
            messagebox.showerror("خطأ", "يرجى ادخال نوع منتج")
            return False
        
        try:
            min_limit = float(self.product_requrid.get() or "0")
            if min_limit < 0:
                messagebox.showerror("خطأ", "يرجى ادخال حد الادنى بشكل صحيح")
                return False

        except ValueError:
            messagebox.showerror("خطأ", "الحد الأدنى يجب أن يكون رقم")
            return False
        
        if not self.product_requrid.get().strip():
            messagebox.showerror("خطأ", "يرجى إدخال حد الادنى منتج")
            return False
   
        if not self.product_supplier.get().strip():
            messagebox.showerror("خطأ", "يرجئ ادخال مورد")
            return False
        

        return True
            
    def okey_save(self):
        if not self.validate_inputs():
            return
        
        try:
            self.save_data()
            self.clear_fields()
            self.ree()
            messagebox.showinfo("نجاح", "تم حفظ البيانات بنجاح.")

        except Exception as e:
            messagebox.showerror("خطأ", f"حدث خطأ أثناء الحفظ: {e}")
            print(e)
        
    def button(self):
        # زر حفظ البيانات
        self.save_data_btn = CTkButton(
            self.show_buying_frame,
            text="حفظ البيانات",
            font=("Arial", 15),
            fg_color="#32CD32",
            hover_color="dark green",
            text_color="black",
            command=self.okey_save
        )
        self.save_data_btn.grid(row=12, column=0, columnspan=3, padx=10, pady=10, sticky="ew")

        self.changeMode = CTkButton(self.show_buying_frame,
                               text="شراء بل دين",
                               font=("Arial", 15),
                               fg_color="#FF9800",
                               hover_color="#F57C00",
                               text_color="black",
                               command=self.ChangeMode)
        self.changeMode.grid(row=13, column=0, columnspan=3,padx=10, pady=10, sticky="ew") 

    def ChangeMode(self):
        if self.HowManyMonth is None:
            self.HowManyMonth = CTkEntry(self.show_buying_frame,font=("Arial",15),placeholder_text="كم شهر")
            self.HowManyMonth.grid(row=11,column=0,columnspan=3,sticky="ew",padx=10)
            self.changeMode.configure(text="شراء عادي")
        else:
            self.changeMode.configure(text="شراء بل دين")
            self.HowManyMonth.destroy()
            self.HowManyMonth = None

    def destroyHowManyMonth(self):
        self.HowManyMonth.destroy()
        self.HowManyMonth=None
    def hide_buying(self):
        if self.show_buying_frame is not None:
            self.show_buying_frame.destroy()
            self.show_buying_frame = None
    def clear_fields(self):
        self.name_product.delete(0,"end")
        self.product_quantity.delete(0,"end")
        self.product_price.delete(0,"end")
        self.product_buying_price.delete(0,"end")
        self.product_type.delete(0,"end")
        self.product_requrid.delete(0,"end")
        self.product_supplier.delete(0,"end")
        self.product_note.delete(0,"end")
        self.datetime.delete(0,"end")
        self.selected_storage2.delete(0,"end")
        self.datetime.insert(0,self.datetime_comeing)
        self.test_data()
    def ree(self):
        for child in self.scroll_buy_frame.winfo_children():
            child.destroy()
        self.data_into_list.insert_data()
class SetupBuyingFrame:
    def __init__(self, buying_frame):
        self.frame = show_buy_frame(buying_frame)

    def setup_buying(self):
        try:
            if self.frame.show_buying_frame is None:
                self.frame.show_buying()
            else:
                self.frame.hide_buying()
        except Exception as e:
            print(f"this error in setup rellode frame : {e}")

    def close_buying(self):
        self.frame.hide_buying()