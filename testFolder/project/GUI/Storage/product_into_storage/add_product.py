from customtkinter import *
from tkinter import messagebox
from datetime import datetime
from project.Database.storge_all_data.DataBaseOfStorge import materials_manage_add_tables
from project.Database.storge_all_data.DataBaseOfStorge import storge_table
# from project.Database.storge_all_data.storage_data import storge_table
from .ShowStorageMenuSelect import SetupStorage

class AddProductWindow:
    def __init__(self, main_storge_frame ,refresh_table=None):
        self.main_storage = main_storge_frame
        
        self.add_window = None
        
        self.add_data = materials_manage_add_tables()
        self.storage_table = storge_table()
        
        self.time = datetime.now()
        self.refresh_table = refresh_table
    def show_add_window(self):
        """إظهار نافذة إضافة منتج جديد"""
        if self.add_window is not None:
            self.add_window.destroy()
            self.add_window = None
            
        self.add_window = CTkToplevel(self.main_storage)
        self.add_window.title("➕ إضافة منتج جديد")
        self.add_window.grid_columnconfigure((0,1),weight=1)
        self.add_window.grid_rowconfigure((0,1),weight=1)
        self.add_window.resizable(False, False)
        
        # وضع النافذة في المنتصف
        self.center_add_window()
        
        # إجبار النافذة على الظهور في المقدمة
        self.add_window.lift()
        self.add_window.focus_force()
        self.add_window.grab_set()  # جعل النافذة modal
        # إعداد المحتوى
        self.setup_add_content()

    def center_add_window(self):
        """وضع نافذة الإضافة في المنتصف"""
        self.add_window.update_idletasks()
        width, height = 500, 700
        screen_width = self.add_window.winfo_screenwidth()
        screen_height = self.add_window.winfo_screenheight()
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2
        self.add_window.geometry(f"{width}x{height}+{x}+{y}")

    def setup_add_content(self):
        # إطار الحقول
        fields_frame = CTkScrollableFrame(self.add_window)
        fields_frame.grid_columnconfigure((0,1),weight=1)
        fields_frame.grid(row=0, column=0,columnspan=2,rowspan=2, sticky="nsew", pady=10)


        # الحقول
        self.create_input_fields(fields_frame)
        self.test_data()
        # الأزرار
        self.create_add_buttons(fields_frame)
    def openSelectedStorge(self):
        self.storage_menu.setup_frame()
    def test_data(self):
        self.name_fields.insert(0,"اسم منتج")
        self.quantity_fields.insert(0,200)
        self.price_fields.insert(0,20)
        self.price_buy.insert(0,10)
        self.alhdaldna_fields.insert(0,10)
        self.morid_fields.insert(0,"اسم مورد")
        self.type_fields.insert(0,"نوع منتج")

    def insertDataIntoEntry(self,ID):
        if not ID:
            messagebox.showerror("خطأ","يجب اختيار مخزن او انشاء مخزن و اخنياره")
            return
        self.the_real_selected_ID =None
        data= self.storage_table.reaid_the_data_in_storge_With_ID(ID)
        for i,datas in enumerate(data):
            # self.ID_storage.clear()
            self.selected_storage.delete(0,"end")
            self.selected_storage.insert("end",datas[1])
            self.the_real_selected_ID = datas[0]
            
            
            print(self.the_real_selected_ID)
    def create_input_fields(self, parent):
        
        # اسم المنتج
        CTkLabel(parent, text="اسم المنتج", font=("Arial", 12, "bold")).grid(row=0, column=0,sticky="w", pady=(10, 5))
        self.name_fields = CTkEntry(parent, height=35, font=("Arial", 12))
        self.name_fields.grid(row=1, column=0,columnspan=2, sticky="ew", pady=10)
        
        # الكمية
        CTkLabel(parent, text="الكمية", font=("Arial", 12, "bold")).grid(row=2, column=0, sticky="w", pady=10)
        self.quantity_fields = CTkEntry(parent, height=35, font=("Arial", 12))
        self.quantity_fields.grid(row=3, column=0, columnspan=2,sticky="ew", pady=10)
        
        # السعر
        CTkLabel(parent, text="السعر", font=("Arial", 12, "bold")).grid(row=4, column=0, sticky="w", pady=10)
        self.price_fields= CTkEntry(parent, height=35, font=("Arial", 12))
        self.price_fields.grid(row=5, column=0,columnspan=2, sticky="ew", pady=10)
        
        CTkLabel(parent, text="سعر شراء", font=("Arial", 12, "bold")).grid(row=6, column=0, sticky="w", pady=10)
        self.price_buy= CTkEntry(parent, height=35, font=("Arial", 12))
        self.price_buy.grid(row=7, column=0,columnspan=2, sticky="ew", pady=10)
        
        # الحالة
        CTkLabel(parent, text="الحالة", font=("Arial", 12, "bold")).grid(row=8, column=0, sticky="w", pady=10)
        status_options = ["متوفر", "نفد", "قريب النفاد", "متوقف"]
        self.satuts_fields = CTkComboBox(parent, values=status_options, height=35,state="readonly")
        self.satuts_fields.set("متوفر")
        self.satuts_fields.grid(row=9, column=0,columnspan=2, sticky="ew", pady=10)
        
        
        CTkLabel(parent, text="مخزون",font=("Arial", 12, "bold")).grid(row=10, column=0, sticky="w", pady=10)
        # 1. جلب المخازن من قاعدة البيانات
        self.selected_storage=CTkEntry(parent,height=35, width=400,font=("Arial", 12))
        self.selected_storage.grid(row=11, column=0, pady=10)

        self.btn =CTkButton(parent,text="اختر المخزن",height=35,width=50,font=("Arial", 12),fg_color="#3498db",command=self.openSelectedStorge)
        self.btn.grid(row=11, column=1,columnspan=2, sticky="e", pady=10)

        self.storage_menu = SetupStorage(parent,ent=self.insertDataIntoEntry)
        # النوع
        CTkLabel(parent, text="النوع", font=("Arial", 12, "bold")).grid(row=12, column=0, sticky="w", pady=10)
        self.type_fields = CTkEntry(parent, height=35, font=("Arial", 12))
        self.type_fields.grid(row=13, column=0,columnspan=2, sticky="ew", pady=10)
        
        # الحد الأدنى
        CTkLabel(parent, text="الحد الأدنى", font=("Arial", 12, "bold")).grid(row=14, column=0, sticky="w", pady=10)
        self.alhdaldna_fields= CTkEntry(parent, height=35, font=("Arial", 12))
        self.alhdaldna_fields.grid(row=15, column=0,columnspan=2, sticky="ew", pady=10)
        
        # المورد
        CTkLabel(parent, text="المورد", font=("Arial", 12, "bold")).grid(row=16, column=0, sticky="w", pady=10)
        self.morid_fields= CTkEntry(parent, height=35, font=("Arial", 12))
        self.morid_fields.grid(row=17, column=0,columnspan=2, sticky="ew", pady=10)

        CTkLabel(parent, text="موعد", font=("Arial", 12, "bold")).grid(row=18, column=0, sticky="w", pady=10)
        self.datetime= CTkEntry(parent, height=35, font=("Arial", 12))
        self.datetime.insert(END,self.time.strftime("%Y-%m-%d %H:%M:%S"))
        self.datetime.grid(row=19, column=0,columnspan=2, sticky="ew", pady=10)
        
        # ملاحظات
        CTkLabel(parent, text="ملاحظات", font=("Arial", 12, "bold")).grid(row=20, column=0, sticky="w", pady=10)
        self.print_fields = CTkEntry(parent, font=("Arial", 11))
        self.print_fields.grid(row=21,columnspan=2, column=0, sticky="ew", pady=10)

    def create_add_buttons(self, parent):
        """إنشاء أزرار الإضافة"""
        # buttons_frame = CTkFrame(parent)
        # buttons_frame.grid(row=22, column=0,columnspan=2, sticky="ew", pady=10)
        # buttons_frame.grid_columnconfigure((0, 1), weight=1)
        # buttons_frame.pack_propagate(False)
        
        # زر الحفظ
        save_btn = CTkButton(parent, text="حفظ المنتج", 
                           height=30, font=("Arial", 12, "bold"),
                           fg_color=("#27AE60", "#229954"),
                           command=self.save_product)
        save_btn.grid(row=22, column=0,columnspan=2, sticky="ew", pady=10)
        
        # زر الحفظ والإضافة مرة أخرى
        save_add_btn = CTkButton(parent, text="حفظ وإضافة آخر", 
                               height=30, font=("Arial", 12, "bold"),
                               fg_color=("#3498DB", "#2980B9"),
                               command=self.save_and_add_another)
        save_add_btn.grid(row=23, column=0,columnspan=2, sticky="ew", pady=10)

    def validate_input(self):
        """التحقق من صحة البيانات المدخلة"""
        # التحقق من الحقول المطلوبة
        if not self.name_fields.get().strip():
            messagebox.showerror("خطأ", "يرجى إدخال اسم المنتج")
            return False
            
        if not self.quantity_fields.get().strip():
            messagebox.showerror("خطأ", "يرجى إدخال الكمية")
            return False
            
        if not self.price_fields.get().strip():
            messagebox.showerror("خطأ", "يرجى إدخال السعر")
            return False
        
        # التحقق من صحة الأرقام
        try:
            quantity = int(self.quantity_fields.get())
            if quantity < 0:
                messagebox.showerror("خطأ", "الكمية يجب أن تكون رقم موجب")
                return False
        except ValueError:
            messagebox.showerror("خطأ", "الكمية يجب أن تكون رقم صحيح")
            return False
            
        try:
            price = float(self.price_fields.get())
            if price < 0:
                messagebox.showerror("خطأ", "السعر يجب أن يكون رقم موجب")
                return False
        except ValueError:
            messagebox.showerror("خطأ", "السعر يجب أن يكون رقم صحيح")
            return False
            
        try:
            min_limit = int(self.alhdaldna_fields.get() or "0")
            if min_limit < 0:
                messagebox.showerror("خطأ", "الحد الأدنى يجب أن يكون رقم موجب")
                return False
        except ValueError:
            messagebox.showerror("خطأ", "الحد الأدنى يجب أن يكون رقم صحيح")
            return False
            
        return True

    def get_form_data(self):
        self.add_data.setup_manage_add_tables(name=self.name_fields.get(),
                                              quantity=self.quantity_fields.get(),
                                              total_quantity=self.quantity_fields.get(),
                                              price=self.price_fields.get(),
                                              status=self.satuts_fields.get(),
                                              required=self.alhdaldna_fields.get(),
                                              supplier=self.morid_fields.get(),
                                              datatime=self.datetime.get(),
                                              type_=self.type_fields.get(),
                                              request_date=self.time,
                                              note=self.print_fields.get(),
                                              buying_price=float(self.price_buy.get()),
                                              stoarge_ID=self.the_real_selected_ID)

    def save_product(self):
        """حفظ المنتج"""
        if not self.validate_input():
            return
            
        try:
            self.get_form_data()
            self.close_add_menu()
            self.refresh_table()
            messagebox.showinfo("نجح", "تم إضافة المنتج بنجاح!")
            
        except Exception as e:
            print(f"Error saveing product: {str(e)}")
        

    def save_and_add_another(self):
        """حفظ المنتج وإضافة آخر"""
        if not self.validate_input():
            return
            
        try:
            self.get_form_data()
            
            self.refresh_table()
        except Exception as e:
            print(f"Error saving product: {str(e)}")

    def clear_form(self):
        pass

    def close_add_menu(self):
        """إغلاق نافذة الإضافة"""
        if self.add_window is not None:
            self.add_window.destroy()
            self.add_window = None
