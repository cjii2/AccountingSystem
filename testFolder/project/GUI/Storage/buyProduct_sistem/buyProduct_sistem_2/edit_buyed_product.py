# -*- coding: utf-8 -*-
"""
ملف تعديل المنتجات
يحتوي على نافذة ووظائف تعديل المنتجات الموجودة
"""

from customtkinter import *
from tkinter import messagebox
from project.Database.storge_all_data.DataBaseOfStorge import materials_manage_add_tables
from project.Database.storge_all_data.cheek_product import cheek_product
# from project.Database.mathing_all import mathing_all

class edit_buyed_product:
    def __init__(self, show_buying_frame):
        self.checker = cheek_product()
        self.checker.checkAll()
        
        self.main_storage = show_buying_frame
        
        self.edit_window = None
        self.current_product_id = None
        self.db = materials_manage_add_tables()

        # self.mathing = mathing_all()

    def show_edit_window(self, product_data):
        """إظهار نافذة تعديل المنتج"""
        if self.edit_window is not None:
            self.edit_window.destroy()
        
        self.edit_window = CTkToplevel(self.main_storage)
        self.edit_window.title("✏️ تعديل المنتج")
        self.edit_window.geometry("500x700")
        self.edit_window.resizable(False, False)
        #اجبار شاشه تكون اول شي
        self.edit_window.lift()
        self.edit_window.attributes('-topmost',True)

        
        # وضع النافذة في المنتصف
        self.center_edit_window()
        
        # معالج الإغلاق
        self.edit_window.protocol("WM_DELETE_WINDOW", self.close_edit_window)
        
        # إعداد المحتوى
        self.setup_edit_content(product_data)

    def center_edit_window(self):
        """وضع نافذة التعديل في المنتصف"""
        self.edit_window.update_idletasks()
        width, height = 500, 700
        screen_width = self.edit_window.winfo_screenwidth()
        screen_height = self.edit_window.winfo_screenheight()
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2
        self.edit_window.geometry(f"{width}x{height}+{x}+{y}")

    def setup_edit_content(self,product_data):
        
        """إعداد محتوى نافذة التعديل"""
        # الإطار الرئيسي
        main_frame = CTkFrame(self.edit_window)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # العنوان
        title_label = CTkLabel(main_frame, text="✏️ تعديل المنتج", 
                              font=("Arial", 18, "bold"))
        title_label.pack(pady=20)
        
        # إطار الحقول
        fields_frame = CTkScrollableFrame(main_frame)
        fields_frame.pack(fill="both", expand=True, padx=20, pady=10)

        # الأزرار
        self.create_edit_buttons(main_frame)
        self.create_edit_fields(fields_frame, product_data)

    def create_edit_fields(self, parent, product_data):
        self.product_id = product_data
        data = self.db.get_product_by_id(product_id=self.product_id)

        # اسم المنتج
        CTkLabel(parent, text="اسم المنتج", font=("Arial", 12, "bold")).pack(anchor="w", pady=(10, 5))
        self.name_edit_fields = CTkEntry(parent, height=35, font=("Arial", 12))
        self.name_edit_fields.insert(0, data[1] or "")
        self.name_edit_fields.pack(fill="x", pady=(0, 10))
        
        # الكمية
        CTkLabel(parent, text="الكمية", font=("Arial", 12, "bold")).pack(anchor="w", pady=(10, 5))
        self.quantity_edit_fields = CTkEntry(parent, height=35, font=("Arial", 12))
        self.quantity_edit_fields.insert(0, str(data[11]) if data[2] is not None else "0")
        self.quantity_edit_fields.pack(fill="x", pady=(0, 10))
        
        # السعر
        CTkLabel(parent, text="السعر", font=("Arial", 12, "bold")).pack(anchor="w", pady=(10, 5))
        self.price_edit_fields = CTkEntry(parent, height=35, font=("Arial", 12))
        self.price_edit_fields.insert(0, str(data[3]) if data[3] is not None else "0.0")
        self.price_edit_fields.pack(fill="x", pady=(0, 10))

        CTkLabel(parent, text="سعر شراء", font=("Arial", 12, "bold")).pack(anchor="w", pady=(10, 5))
        self.price_edit_buy = CTkEntry(parent, height=35, font=("Arial", 12))
        self.price_edit_buy.insert(0, str(data[13]) if data[13] is not None else "0.0")
        self.price_edit_buy.pack(fill="x", pady=(0, 10))
        
        # الحالة
        CTkLabel(parent, text="الحالة", font=("Arial", 12, "bold")).pack(anchor="w", pady=(10, 5))
        status_options = ["متوفر", "نفد", "قريب النفاد", "متوقف"]
        self.stauts_edit_fields= CTkComboBox(parent, values=status_options, height=35,state="readonly")
        self.stauts_edit_fields.set(data[4] if data[4] else "متوفر")
        self.stauts_edit_fields.pack(fill="x", pady=(0, 10))
        
        # النوع
        CTkLabel(parent, text="النوع", font=("Arial", 12, "bold")).pack(anchor="w", pady=(10, 5))
        self.type_edit_fields= CTkEntry(parent, height=35, font=("Arial", 12))
        self.type_edit_fields.insert(0, data[5] or "")
        self.type_edit_fields.pack(fill="x", pady=(0, 10))
        
        # الحد الأدنى
        CTkLabel(parent, text="الحد الأدنى", font=("Arial", 12, "bold")).pack(anchor="w", pady=(10, 5))
        self.alhdaldna_edit_fields = CTkEntry(parent, height=35, font=("Arial", 12))
        self.alhdaldna_edit_fields.insert(0, str(data[6]) if data[6] is not None else "0")
        self.alhdaldna_edit_fields.pack(fill="x", pady=(0, 10))
        
        # المورد
        CTkLabel(parent, text="المورد", font=("Arial", 12, "bold")).pack(anchor="w", pady=(10, 5))
        self.morid_edit_fields = CTkEntry(parent, height=35, font=("Arial", 12))
        self.morid_edit_fields.insert(0, data[7] or "")
        self.morid_edit_fields.pack(fill="x", pady=(0, 10))
        
        
        # ملاحظات
        CTkLabel(parent, text="ملاحظات", font=("Arial", 12, "bold")).pack(anchor="w", pady=(10, 5))
        self.note_edit_fields = CTkEntry(parent, font=("Arial", 11))
        self.note_edit_fields.insert(0,data[9]or"")
        self.note_edit_fields.pack(fill="x", pady=(0, 10))

    def create_edit_buttons(self, parent):
        """إنشاء أزرار التعديل"""
        buttons_frame = CTkFrame(parent, height=60)
        buttons_frame.pack(fill="x", padx=20, pady=10)
        buttons_frame.pack_propagate(False)
        
        # زر الحفظ
        save_btn = CTkButton(buttons_frame, text="💾 حفظ التعديلات", 
                           height=40, font=("Arial", 12, "bold"),
                           fg_color=("#27AE60", "#229954"),
                           command=self.save_changes)
        save_btn.pack(side="right", padx=10, pady=10)
        
        # زر الإلغاء
        cancel_btn = CTkButton(buttons_frame, text="❌ إلغاء", 
                             height=40, font=("Arial", 12, "bold"),
                             fg_color=("#E74C3C", "#C0392B"),
                             command=self.close_edit_window)
        cancel_btn.pack(side="left", padx=10, pady=10)

    def validate_input(self):
        """التحقق من صحة البيانات المدخلة"""
        # التحقق من الحقول المطلوبة
        if not self.name_edit_fields.get().strip():
            messagebox.showerror("خطأ", "يرجى إدخال اسم المنتج")
            return False
            
        if not self.quantity_edit_fields.get().strip():
            messagebox.showerror("خطأ", "يرجى إدخال الكمية")
            return False
            
        if not self.price_edit_fields.get().strip():
            messagebox.showerror("خطأ", "يرجى إدخال السعر")
            return False
        
        if not self.price_edit_buy.get().strip():
            messagebox.showerror("خطأ", "يرجى إدخال السعر")
            return False
        
        # التحقق من صحة الأرقام
        try:
            quantity = float(self.quantity_edit_fields.get())
            if quantity < 0:
                messagebox.showerror("خطأ", "الكمية يجب أن تكون رقم موجب")
                return False
        except ValueError:
            messagebox.showerror("خطأ", "الكمية يجب أن تكون رقم صحيح")
            return False
            
        try:
            price = float(self.price_edit_fields.get())
            if price < 0:
                messagebox.showerror("خطأ", "السعر يجب أن يكون رقم موجب")
                return False
        except ValueError:
            messagebox.showerror("خطأ", "السعر يجب أن يكون رقم صحيح")
            return False
        
        try:
            price = float(self.price_edit_buy.get())
            if price < 0:
                messagebox.showerror("خطأ", "السعر يجب أن يكون رقم موجب")
                return False
        except ValueError:
            messagebox.showerror("خطأ", "السعر يجب أن يكون رقم صحيح")
            return False
            
        try:
            min_limit = float(self.alhdaldna_edit_fields.get() or "0")
            if min_limit < 0:
                messagebox.showerror("خطأ", "الحد الأدنى يجب أن يكون رقم موجب")
                return False
        except ValueError:
            messagebox.showerror("خطأ", "الحد الأدنى يجب أن يكون رقم صحيح")
            return False
            
        return True

    def get_form_data(self):
        """الحصول على بيانات النموذج"""
        self.db.update_product(product_id=self.product_id,
                               name=self.name_edit_fields.get().strip(),
                               quantity=float(self.quantity_edit_fields.get()),
                               total_quantity=float(self.quantity_edit_fields.get()),
                               price=float(self.price_edit_fields.get()),
                               status=self.stauts_edit_fields.get().strip(),
                               type_=self.type_edit_fields.get().strip(),
                               required=float(self.alhdaldna_edit_fields.get() or "0"),
                               supplier=self.morid_edit_fields.get().strip(),
                               datetime=None,
                               total_price=float(self.price_edit_buy.get()),
                               notes=self.note_edit_fields.get())
                                

    def save_changes(self):
        """حفظ التعديلات"""
        if not self.validate_input():
            return
            
        try:
            self.get_form_data()
            self.checker.check_product()
            # self.mathing.delete_sale()
            
            self.close_edit_window()
            messagebox.showinfo("نجح", "تم تحديث المنتج بنجاح!")
           
        except Exception as e:
            messagebox.showerror("خطأ", f"فشل في تحديث المنتج: {str(e)}")

    def close_edit_window(self):
        """إغلاق نافذة التعديل"""
        if self.edit_window:
            self.edit_window.destroy()
            self.edit_window = None
            self.current_product_id = None