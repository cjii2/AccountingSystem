import sys
import os
# إضافة المسار الرئيسي للمشروع
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
from project.Database.empyloes_database import clients
from customtkinter import *
from tkinter import messagebox
from datetime import *
from .cards import cards
class addingPageClient:
    def __init__(self, workerRoot, refresh_callback=None):
        self.clien = clients.EmployeeManage()
        
        self.workerroot = workerRoot
        self.refresh_callback = refresh_callback
    def add_page_client(self):
        self.addtoplevel=CTkToplevel(self.workerroot)
        #وضع شاشه بل نص
        self.center_add_worker_window()
        self.addtoplevel.attributes("-topmost", True)
        #adding frame
        self.adding_frame()
        #adding labels
        self.adding_labels()
        #adding entrys
        self.adding_entrys()
        #adding buttons
        self.adding_buttons()
        #setting time
        self.now = datetime.now()
        self.nowxx = self.now.strftime("%Y-%m-%d %H:%M:%S")


        self.addtoplevel.mainloop()
    def save_to_database(self):
        """دالة منفصلة لحفظ البيانات"""
        # تحويل حالة الموظف للإنجليزية (افتراضياً نشط)
        employee_status = "active"
        
        self.clien.add_employee(
            full_name=self.add_entry_name.get(),
            phone_number=self.add_entry_phone.get(),
            email=self.add_entry_email.get(),
            address=self.add_entry_address.get(),
            gender=self.add_combo_gender.get(),
            birth_date=self.add_entry_age.get(),
            salary=float(self.add_entry_salary.get()),
            hire_date=self.nowxx,
            department=self.add_employee_department_entry.get(),  # قيمة افتراضية فارغة
            position=self.add_entry_jobtype.get(),  # استخدام نوع الوظيفة كمنصب
            employee_status=employee_status,
            emergency_contact=self.add_employee_contact_entry.get(),  # استخدام القيمة من الحقل
        )

    def clear_fields(self):
        """دالة لمسح جميع الحقول"""
        self.add_entry_name.delete(0, 'end')
        self.add_entry_email.delete(0, 'end')
        self.add_entry_phone.delete(0, 'end')
        self.add_entry_address.delete(0, 'end')
        self.add_entry_jobtype.delete(0, 'end')
        self.add_entry_age.delete(0, 'end')
        self.add_entry_salary.delete(0, 'end')
        self.add_employee_contact_entry.delete(0, 'end')
        self.add_combo_gender.set("ذكر")  # إعادة تعيين القيمة الافتراضية

        
    def adding_data_to_database(self):
        try:
            # التحقق من الاسم
            if self.add_entry_name.get() == "":
                messagebox.showerror("خطأ", "يرجي ادخال اسم الموظف")
                return
            
            # التحقق من الإيميل
            if self.add_entry_email.get() == "":
                messagebox.showerror("خطأ", "يرجى ادخال ايميل")
                return
            
            # التحقق من الجنس
            if self.add_combo_gender.get() not in ["ذكر", "أنثى"]:
                messagebox.showerror("خطأ", "يرجى اختيار الجنس")
                return
            
            # التحقق من الراتب
            if self.add_entry_salary.get() == "":
                messagebox.showerror("خطأ", "يرجى ادخال الراتب")
                return
            
            try:
                salary = float(self.add_entry_salary.get())
                if salary < 0:
                    messagebox.showerror("خطأ", "يرجى ادخال راتب موجب")
                    return
            except ValueError:
                messagebox.showerror("خطأ", "يرجى ادخال راتب صحيح")
                return
            
            # التحقق من العمر (اختياري)
            if self.add_entry_age.get() != "":
                if not self.add_entry_age.get().isdigit():
                    messagebox.showerror("خطأ", "يرجى ادخال عمر صحيح")
                    return
                elif int(self.add_entry_age.get()) <= 0:
                    messagebox.showerror("خطأ", "يرجى ادخال عمر موجب")
                    return
            
            # إذا وصلنا هنا، كل البيانات صحيحة
            self.save_to_database()
            
            # تحديث الكروت إذا كانت الدالة متوفرة
            if self.refresh_callback:
                self.refresh_callback()
                
            
            self.addtoplevel.destroy()
            
        except Exception as e:
            messagebox.showerror("خطأ", f"حدث خطأ: {str(e)}")
            print(e)



    def adding_data_to_database_again(self):
        try:
            # التحقق من الاسم
            if self.add_entry_name.get() == "":
                messagebox.showerror("خطأ", "يرجي ادخال اسم الموظف")
                return
            
            # التحقق من الإيميل
            if self.add_entry_email.get() == "":
                messagebox.showerror("خطأ", "يرجى ادخال ايميل")
                return
            
            # التحقق من الجنس
            if self.add_combo_gender.get() not in ["ذكر", "أنثى"]:
                messagebox.showerror("خطأ", "يرجى اختيار الجنس")
                return
            
            # التحقق من الراتب
            if self.add_entry_salary.get() == "":
                messagebox.showerror("خطأ", "يرجى ادخال الراتب")
                return
            
            try:
                salary = float(self.add_entry_salary.get())
                if salary < 0:
                    messagebox.showerror("خطأ", "يرجى ادخال راتب موجب")
                    return
            except ValueError:
                messagebox.showerror("خطأ", "يرجى ادخال راتب صحيح")
                return
            
            # التحقق من العمر (اختياري)
            if self.add_entry_age.get() != "":
                if not self.add_entry_age.get().isdigit():
                    messagebox.showerror("خطأ", "يرجى ادخال عمر صحيح")
                    return
                elif int(self.add_entry_age.get()) <= 0:
                    messagebox.showerror("خطأ", "يرجى ادخال عمر موجب")
                    return
            
            # إذا وصلنا هنا، كل البيانات صحيحة
            self.save_to_database()
            
            # تحديث الكروت إذا كانت الدالة متوفرة
            if self.refresh_callback:
                self.refresh_callback()
                
            
            
            # مسح الحقول للإدخال الجديد
            self.clear_fields()
            
        except Exception as e:
            messagebox.showerror("خطأ", f"حدث خطأ: {str(e)}")
            print(e)

    def adding_frame(self):
        # إعداد الشبكة الرئيسية للنافذة
        self.addtoplevel.grid_columnconfigure(0, weight=1)
        self.addtoplevel.grid_columnconfigure(1, weight=1)
        
        # إطار الاسم - الصف 0، العمود 1
        self.add_frame_name = CTkFrame(master=self.addtoplevel, fg_color="#2b2b2b", corner_radius=8)
        self.add_frame_name.grid(row=0, column=1, padx=10, pady=5, sticky="ew")
        
        # إطار الإيميل - الصف 0، العمود 0
        self.add_frame_email = CTkFrame(master=self.addtoplevel, fg_color="#2b2b2b", corner_radius=8)
        self.add_frame_email.grid(row=0, column=0, padx=10, pady=5, sticky="ew")

        # إطار رقم الهاتف - الصف 1، العمود 1
        self.add_frame_phone = CTkFrame(master=self.addtoplevel, fg_color="#2b2b2b", corner_radius=8)
        self.add_frame_phone.grid(row=1, column=1, padx=10, pady=5, sticky="ew")
        
        # إطار العنوان - الصف 1، العمود 0
        self.add_frame_address = CTkFrame(master=self.addtoplevel, fg_color="#2b2b2b", corner_radius=8)
        self.add_frame_address.grid(row=1, column=0, padx=10, pady=5, sticky="ew")

        # إطار نوع الوظيفة - الصف 2، العمود 1
        self.add_frame_jobtype = CTkFrame(master=self.addtoplevel, fg_color="#2b2b2b", corner_radius=8)
        self.add_frame_jobtype.grid(row=2, column=1, padx=10, pady=5, sticky="ew")
        
        # إطار الجنس - الصف 2، العمود 0
        self.add_frame_gender = CTkFrame(master=self.addtoplevel, fg_color="#2b2b2b", corner_radius=8)
        self.add_frame_gender.grid(row=2, column=0, padx=10, pady=5, sticky="ew")

        # إطار العمر - الصف 3، العمود 1
        self.add_frame_age = CTkFrame(master=self.addtoplevel, fg_color="#2b2b2b", corner_radius=8)
        self.add_frame_age.grid(row=3, column=1, padx=10, pady=5, sticky="ew")
        
        # إطار الراتب - الصف 3، العمود 0
        self.add_frame_salary = CTkFrame(master=self.addtoplevel, fg_color="#2b2b2b", corner_radius=8)
        self.add_frame_salary.grid(row=3, column=0, padx=10, pady=5, sticky="ew")

        # إطار رقم الطوارئ - الصف 4، يمتد عبر العمودين
        self.employee_contact_frame = CTkFrame(master=self.addtoplevel, fg_color="#2b2b2b", corner_radius=8)
        self.employee_contact_frame.grid(row=4, column=0, padx=10, pady=5, sticky="ew")

        self.employee_department_frame = CTkFrame(master=self.addtoplevel, fg_color="#2b2b2b", corner_radius=8)
        self.employee_department_frame.grid(row=4, column=1,  padx=10, pady=5, sticky="ew")

    def adding_labels(self):
        # تسميات الحقول
        CTkLabel(self.add_frame_name, text="اسم الموظف", font=("Arial", 12, "bold"), 
                text_color='#ffffff').grid(row=0, column=0, pady=(10,5), sticky="n")
        CTkLabel(self.add_frame_email, text="الإيميل", font=("Arial", 12, "bold"), 
                text_color='#ffffff').grid(row=0, column=0, pady=(10,5), sticky="n")
        
        CTkLabel(self.add_frame_phone, text="رقم الهاتف", font=("Arial", 12, "bold"), 
                text_color='#ffffff').grid(row=0, column=0, pady=(10,5), sticky="n")
        CTkLabel(self.add_frame_address, text="العنوان", font=("Arial", 12, "bold"), 
                text_color='#ffffff').grid(row=0, column=0, pady=(10,5), sticky="n")
        
        CTkLabel(self.add_frame_jobtype, text="نوع الوظيفة", font=("Arial", 12, "bold"), 
                text_color='#ffffff').grid(row=0, column=0, pady=(10,5), sticky="n")
        CTkLabel(self.add_frame_gender, text="الجنس", font=("Arial", 12, "bold"), 
                text_color='#ffffff').grid(row=0, column=0, pady=(10,5), sticky="n")
        
        CTkLabel(self.add_frame_age, text="العمر", font=("Arial", 12, "bold"), 
                text_color='#ffffff').grid(row=0, column=0, pady=(10,5), sticky="n")
        CTkLabel(self.add_frame_salary, text="الراتب", font=("Arial", 12, "bold"), 
                text_color='#ffffff').grid(row=0, column=0, pady=(10,5), sticky="n")
        
        CTkLabel(self.employee_contact_frame, text="رقم الطوارئ", font=("Arial", 12, "bold"), 
                text_color='#ffffff').grid(row=0, column=0, pady=(10,5), sticky="n")
        
        CTkLabel(self.employee_department_frame, text="قسم العمل", font=("Arial", 12, "bold"), 
                text_color='#ffffff').grid(row=0, column=0, pady=(10,5), sticky="n")

    def adding_entrys(self):
        # إعداد الشبكة لكل إطار
        for frame in [self.add_frame_name, self.add_frame_email, self.add_frame_phone, 
                     self.add_frame_address, self.add_frame_jobtype, self.add_frame_gender,
                     self.add_frame_age, self.add_frame_salary, self.employee_contact_frame ,self.employee_department_frame]:
            frame.grid_columnconfigure(0, weight=1)
        
        # حقول الإدخال
        self.add_entry_name = CTkEntry(master=self.add_frame_name, placeholder_text="أدخل الاسم الكامل...", 
                                    height=35, corner_radius=8, font=("Arial", 11))
        self.add_entry_name.grid(row=1, column=0, padx=10, pady=(0,10), sticky="ew")
        
        self.add_entry_email = CTkEntry(master=self.add_frame_email, placeholder_text="example@email.com", 
                                        height=35, corner_radius=8, font=("Arial", 11))
        self.add_entry_email.grid(row=1, column=0, padx=10, pady=(0,10), sticky="ew")
        
        self.add_entry_phone = CTkEntry(master=self.add_frame_phone, placeholder_text="05xxxxxxxx", 
                                        height=35, corner_radius=8, font=("Arial", 11))
        self.add_entry_phone.grid(row=1, column=0, padx=10, pady=(0,10), sticky="ew")
        
        self.add_entry_address = CTkEntry(master=self.add_frame_address, placeholder_text="العنوان (اختياري)", 
                                        height=35, corner_radius=8, font=("Arial", 11))
        self.add_entry_address.grid(row=1, column=0, padx=10, pady=(0,10), sticky="ew")
        
        self.add_entry_jobtype = CTkEntry(master=self.add_frame_jobtype, placeholder_text="مثل: محاسب، مطور...", 
                                        height=35, corner_radius=8, font=("Arial", 11))
        self.add_entry_jobtype.grid(row=1, column=0, padx=10, pady=(0,10), sticky="ew")
        
        self.add_combo_gender = CTkSegmentedButton(master=self.add_frame_gender, values=["ذكر", "أنثى"], 
                                                height=35, corner_radius=8, font=("Arial", 11))
        self.add_combo_gender.grid(row=1, column=0, padx=10, pady=(0,10), sticky="ew")
        self.add_combo_gender.set("ذكر")  # قيمة افتراضية
        
        self.add_entry_age = CTkEntry(master=self.add_frame_age, placeholder_text="العمر (اختياري)", 
                                    height=35, corner_radius=8, font=("Arial", 11))
        self.add_entry_age.grid(row=1, column=0, padx=10, pady=(0,10), sticky="ew")
        
        self.add_entry_salary = CTkEntry(master=self.add_frame_salary, placeholder_text="الراتب", 
                                        height=35, corner_radius=8, font=("Arial", 11))
        self.add_entry_salary.grid(row=1, column=0, padx=10, pady=(0,10), sticky="ew")

        # حقل رقم الطوارئ
        self.add_employee_contact_entry = CTkEntry(master=self.employee_contact_frame, height=35, 
                                                 placeholder_text="رقم طوارئ(اختياري)", 
                                                 corner_radius=8, font=("Arial", 11))
        self.add_employee_contact_entry.grid(row=1, column=0, padx=10, pady=(0,10), sticky="ew")

        self.add_employee_department_entry = CTkEntry(master=self.employee_department_frame, height=35, 
                                                 placeholder_text="قسم عمل (اختياري)", 
                                                 corner_radius=8, font=("Arial", 11))
        self.add_employee_department_entry.grid(row=1, column=0, padx=10, pady=(0,10), sticky="ew")
        


    def center_add_worker_window(self):
            self.addtoplevel.update_idletasks()
            width, height = 700, 600
            screen_width = self.addtoplevel.winfo_screenwidth()
            screen_height = self.addtoplevel.winfo_screenheight()
            x = (screen_width - width) // 2
            y = (screen_height - height) // 2
            self.addtoplevel.geometry(f"{width}x{height}+{x}+{y}")
            self.addtoplevel.title("اضافة موظف")

    def adding_buttons(self):
        # إطار الأزرار
        self.buttons_frame = CTkFrame(master=self.addtoplevel, fg_color="transparent")
        self.buttons_frame.grid(row=5, column=0, columnspan=2, pady=20, sticky="ew")
        self.buttons_frame.grid_columnconfigure(0, weight=1)
        self.buttons_frame.grid_columnconfigure(1, weight=1)
        
        # زر حفظ وخروج
        self.save_worker_button = CTkButton(master=self.buttons_frame, text="حفظ و خروج", 
                                          command=self.adding_data_to_database, text_color='#ffffff',
                                          height=40, corner_radius=8, font=("Arial", 12, "bold"))
        self.save_worker_button.grid(row=0, column=0, padx=10, pady=5, sticky="ew")

        # زر حفظ وجديد
        self.save_worker_button_agian = CTkButton(master=self.buttons_frame, text="حفظ و جديد", 
                                                command=self.adding_data_to_database_again,text_color='#ffffff',
                                                height=40, corner_radius=8, font=("Arial", 12, "bold"))
        self.save_worker_button_agian.grid(row=0, column=1, padx=10, pady=5, sticky="ew")

