import sys
import os
from tkinter import messagebox
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
from customtkinter import *
from project.Database.empyloes_database import clients


class Editworker:
    def __init__(self, workerRoot, refresh_callback=None ):
        self.workerroot = workerRoot
        # نخليها أوضح: مدير العملاء
        self.client_manager = clients.EmployeeManage()
        self.refresh_callback = refresh_callback

    def edit_page_client(self, employee_data):
        self.employee_id = employee_data
        print(f"تم استلام بيانات الموظف: {employee_data}")
        
        self.edittoplevel = CTkToplevel(self.workerroot)
        self.edittoplevel.lift()
        self.edittoplevel.focus()
        self.edittoplevel.attributes("-topmost", True)
        self.edittoplevel.overrideredirect(True)
        

        # بناء الواجهة
        self.editing_frame()
        self.editing_labels()
        self.editing_entrys()
        self.editing_buttons()
        self.center_edit_worker_window()
        
        
        # ملء الحقول لو فيه بيانات
        
        self.fill_fields_with_data(self.employee_id)
    def center_edit_worker_window(self):
            self.edittoplevel.update_idletasks()
            width, height = 700, 600
            screen_width = self.edittoplevel.winfo_screenwidth()
            screen_height = self.edittoplevel.winfo_screenheight()
            x = (screen_width - width) // 2
            y = (screen_height - height) // 2
            self.edittoplevel.geometry(f"{width}x{height}+{x}+{y}")
            self.edittoplevel.title("تعديل موظفين")
    def save_and_exit(self):
        """حفظ التعديلات وإغلاق النافذة"""
        try:
            if not self.employee_id:
                print("خطأ: لا يوجد ID للموظف")
                return
            
            self.client_manager.update_employee(
                employee_id=self.employee_id,
                full_name=self.edit_entry_name.get(),
                phone_number=self.edit_entry_phone.get(),
                email=self.edit_entry_email.get(),
                address=self.edit_entry_address.get(),
                gender=self.edit_combo_gender.get(),
                birth_date=self.edit_entry_age.get(),
                salary=self.edit_entry_salary.get(),
                department=self.edit_employee_department_entry.get(),
                position=self.edit_entry_jobtype.get(),
                emergency_contact=self.edit_employee_contact_entry.get()
            )
            
        except Exception as a:
            print(f"خطأ في الحفظ: {a}")

    def fill_fields_with_data(self,employee_data):
        """ملء الحقول بالبيانات الحالية للموظف"""
        try:
            # [0] = Employee_ID
            # [1] = full_name
            # [2] = phone_number
            # [3] = email
            # [4] = address
            # [5] = gender ← هنا الجنس
            # [6] = birth_date ← هنا العمر/تاريخ الميلاد
            # [7] = salary
            # [8] = hire_date
            # [9] = department
            # [10] = position
            # [11] = employee_status
            # [12] = emergency_contact
            data = self.client_manager.get_employee_by_id(employee_id=employee_data)
            self.edit_entry_name.insert(0, str(data[1] or ""))
            self.edit_entry_phone.insert(0, int(data[2] or ""))
            self.edit_entry_email.insert(0, str(data[3] or ""))
            self.edit_entry_address.insert(0, str(data[4] or ""))
            self.edit_entry_age.insert(0, int(data[6] or ""))
            self.edit_entry_salary.insert(0, float(data[7] or ""))
            self.edit_employee_contact_entry.insert(0, int(data[12] or ""))
            self.edit_employee_department_entry.insert(0, str(data[9] or ""))
            self.edit_entry_jobtype.insert(0, str(data[10] or ""))

            # Gender
            if data[5]:
                gender = str(data[6]).lower()
                if gender in ['male', 'ذكر', 'm']:
                    self.edit_combo_gender.set("ذكر")
                elif gender in ['female', 'أنثى', 'f']:
                    self.edit_combo_gender.set("أنثى")

            print("تم ملء الحقول بنجاح!")

        except Exception as e:
            print(f"خطأ في ملء الحقول: {e}")

    def cheek_the_data(self):
        try:
            if self.edit_entry_name.get() == "":
                messagebox.showerror("خطأ", "يرجي ادخال اسم الموظف")
                return
            
            if self.edit_entry_email.get() == "":
                messagebox.showerror("خطأ", "يرجى ادخال ايميل")
                return
            
            if self.edit_combo_gender.get() not in ["ذكر", "أنثى"]:
                messagebox.showerror("خطأ", "يرجى اختيار الجنس")
                return
            
            if self.edit_entry_salary.get() == "":
                messagebox.showerror("خطأ", "يرجى ادخال الراتب")
                return
            
            try:
                salary = float(self.edit_entry_salary.get())
                if salary < 0:
                    messagebox.showerror("خطأ", "يرجى ادخال راتب موجب")
                    return
            except ValueError:
                messagebox.showerror("خطأ", "يرجى ادخال راتب صحيح")
                return
            
            if self.edit_entry_age.get() != "":
                if not self.edit_entry_age.get().isdigit():
                    messagebox.showerror("خطأ", "يرجى ادخال عمر صحيح")
                    return
                elif int(self.edit_entry_age.get()) <= 0:
                    messagebox.showerror("خطأ", "يرجى ادخال عمر موجب")
                    return
                
            if not self.edit_entry_phone.get().isdigit():
                messagebox.showerror("خطأ","ادخل رقم هاتف صحيح")
                return
            
            if self.edit_employee_contact_entry.get() == "":
                self.edit_employee_contact_entry.delete(0, END)

            elif not self.edit_employee_contact_entry.get().isdigit():
                messagebox.showerror("خطأ","ادخل رقم هاتف للطوارئ صحيح")
                return
            

                
            self.save_and_exit()
            print("تم حفظ التعديلات بنجاح!")
            
            if self.refresh_callback:
                self.refresh_callback()
                print("تم تحديث الكروت!")
            
            self.cancel_edit()
            
        except Exception as e:
            print(f"خطأ في حفظ البيانات: {e}")

    def editing_frame(self):
        self.edittoplevel.grid_columnconfigure(0, weight=1)
        self.edittoplevel.grid_columnconfigure(1, weight=1)
        
        self.edit_frame_name = CTkFrame(self.edittoplevel, fg_color="#2b2b2b", corner_radius=8)
        self.edit_frame_name.grid(row=0, column=1, padx=10, pady=5, sticky="ew")
        
        self.edit_frame_email = CTkFrame(self.edittoplevel, fg_color="#2b2b2b", corner_radius=8)
        self.edit_frame_email.grid(row=0, column=0, padx=10, pady=5, sticky="ew")

        self.edit_frame_phone = CTkFrame(self.edittoplevel, fg_color="#2b2b2b", corner_radius=8)
        self.edit_frame_phone.grid(row=1, column=1, padx=10, pady=5, sticky="ew")
        
        self.edit_frame_address = CTkFrame(self.edittoplevel, fg_color="#2b2b2b", corner_radius=8)
        self.edit_frame_address.grid(row=1, column=0, padx=10, pady=5, sticky="ew")

        self.edit_frame_jobtype = CTkFrame(self.edittoplevel, fg_color="#2b2b2b", corner_radius=8)
        self.edit_frame_jobtype.grid(row=2, column=1, padx=10, pady=5, sticky="ew")
        
        self.edit_frame_gender = CTkFrame(self.edittoplevel, fg_color="#2b2b2b", corner_radius=8)
        self.edit_frame_gender.grid(row=2, column=0, padx=10, pady=5, sticky="ew")

        self.edit_frame_age = CTkFrame(self.edittoplevel, fg_color="#2b2b2b", corner_radius=8)
        self.edit_frame_age.grid(row=3, column=1, padx=10, pady=5, sticky="ew")
        
        self.edit_frame_salary = CTkFrame(self.edittoplevel, fg_color="#2b2b2b", corner_radius=8)
        self.edit_frame_salary.grid(row=3, column=0, padx=10, pady=5, sticky="ew")

        # كل واحد عمود لحاله
        self.edit_contact_frame = CTkFrame(self.edittoplevel, fg_color="#2b2b2b", corner_radius=8)
        self.edit_contact_frame.grid(row=4, column=0, padx=10, pady=5, sticky="ew")

        self.edit_department_frame = CTkFrame(self.edittoplevel, fg_color="#2b2b2b", corner_radius=8)
        self.edit_department_frame.grid(row=4, column=1, padx=10, pady=5, sticky="ew")

    def editing_labels(self):
        CTkLabel(self.edit_frame_name, text="اسم الموظف", font=("Arial", 12, "bold"), text_color='#ffffff').grid(row=0, column=0, pady=(10,5))
        CTkLabel(self.edit_frame_email, text="الإيميل", font=("Arial", 12, "bold"), text_color='#ffffff').grid(row=0, column=0, pady=(10,5))
        CTkLabel(self.edit_frame_phone, text="رقم الهاتف", font=("Arial", 12, "bold"), text_color='#ffffff').grid(row=0, column=0, pady=(10,5))
        CTkLabel(self.edit_frame_address, text="العنوان", font=("Arial", 12, "bold"), text_color='#ffffff').grid(row=0, column=0, pady=(10,5))
        CTkLabel(self.edit_frame_jobtype, text="نوع الوظيفة", font=("Arial", 12, "bold"), text_color='#ffffff').grid(row=0, column=0, pady=(10,5))
        CTkLabel(self.edit_frame_gender, text="الجنس", font=("Arial", 12, "bold"), text_color='#ffffff').grid(row=0, column=0, pady=(10,5))
        CTkLabel(self.edit_frame_age, text="العمر", font=("Arial", 12, "bold"), text_color='#ffffff').grid(row=0, column=0, pady=(10,5))
        CTkLabel(self.edit_frame_salary, text="الراتب", font=("Arial", 12, "bold"), text_color='#ffffff').grid(row=0, column=0, pady=(10,5))
        CTkLabel(self.edit_contact_frame, text="رقم الطوارئ", font=("Arial", 12, "bold"), text_color='#ffffff').grid(row=0, column=0, pady=(10,5))
        CTkLabel(self.edit_department_frame, text="قسم العمل", font=("Arial", 12, "bold"), text_color='#ffffff').grid(row=0, column=0, pady=(10,5))

    def editing_entrys(self):
        frames = [
            self.edit_frame_name, self.edit_frame_email, self.edit_frame_phone,
            self.edit_frame_address, self.edit_frame_jobtype, self.edit_frame_gender,
            self.edit_frame_age, self.edit_frame_salary, self.edit_contact_frame,
            self.edit_department_frame
        ]
        for frame in frames:
            frame.grid_columnconfigure(0, weight=1)
        
        # نستخدم placeholder فاضي ونعبّي لاحقاً
        self.edit_entry_name = CTkEntry(self.edit_frame_name, placeholder_text="", height=35, corner_radius=8, font=("Arial", 11))
        self.edit_entry_name.grid(row=1, column=0, padx=10, pady=(0,10), sticky="ew")
        
        self.edit_entry_email = CTkEntry(self.edit_frame_email, placeholder_text="", height=35, corner_radius=8, font=("Arial", 11))
        self.edit_entry_email.grid(row=1, column=0, padx=10, pady=(0,10), sticky="ew")
        
        self.edit_entry_phone = CTkEntry(self.edit_frame_phone, placeholder_text="", height=35, corner_radius=8, font=("Arial", 11))
        self.edit_entry_phone.grid(row=1, column=0, padx=10, pady=(0,10), sticky="ew")
        
        self.edit_entry_address = CTkEntry(self.edit_frame_address, placeholder_text="", height=35, corner_radius=8, font=("Arial", 11))
        self.edit_entry_address.grid(row=1, column=0, padx=10, pady=(0,10), sticky="ew")
        
        self.edit_entry_jobtype = CTkEntry(self.edit_frame_jobtype, placeholder_text="", height=35, corner_radius=8, font=("Arial", 11))
        self.edit_entry_jobtype.grid(row=1, column=0, padx=10, pady=(0,10), sticky="ew")
        
        self.edit_combo_gender = CTkSegmentedButton(self.edit_frame_gender, values=["ذكر", "أنثى"], height=35, corner_radius=8, font=("Arial", 11))
        self.edit_combo_gender.grid(row=1, column=0, padx=10, pady=(0,10), sticky="ew")
        self.edit_combo_gender.set("ذكر")
        
        self.edit_entry_age = CTkEntry(self.edit_frame_age, placeholder_text="", height=35, corner_radius=8, font=("Arial", 11))
        self.edit_entry_age.grid(row=1, column=0, padx=10, pady=(0,10), sticky="ew")
        
        self.edit_entry_salary = CTkEntry(self.edit_frame_salary, placeholder_text="", height=35, corner_radius=8, font=("Arial", 11))
        self.edit_entry_salary.grid(row=1, column=0, padx=10, pady=(0,10), sticky="ew")

        self.edit_employee_contact_entry = CTkEntry(self.edit_contact_frame, placeholder_text="", height=35, corner_radius=8, font=("Arial", 11))
        self.edit_employee_contact_entry.grid(row=1, column=0, padx=10, pady=(0,10), sticky="ew")

        self.edit_employee_department_entry = CTkEntry(self.edit_department_frame, placeholder_text="", height=35, corner_radius=8, font=("Arial", 11))
        self.edit_employee_department_entry.grid(row=1, column=0, padx=10, pady=(0,10), sticky="ew")


    def editing_buttons(self):
        self.editbuttons_frame = CTkFrame(self.edittoplevel, fg_color="transparent")
        self.editbuttons_frame.grid(row=5, column=0, columnspan=2, pady=20, sticky="ew")
        self.editbuttons_frame.grid_columnconfigure(0, weight=1)
        self.editbuttons_frame.grid_columnconfigure(1, weight=1)
        
        self.editsave_worker_button = CTkButton(
            self.editbuttons_frame, text="حفظ و خروج", text_color='#ffffff',
            height=40, corner_radius=8, font=("Arial", 12, "bold"),
            command=self.cheek_the_data
        )
        self.editsave_worker_button.grid(row=0, column=0, padx=10, pady=5, sticky="ew")

        self.cancel_button = CTkButton(
            self.editbuttons_frame, text="إلغاء", text_color='#ffffff', fg_color="#E30022",
            height=40, corner_radius=8, font=("Arial", 12, "bold"),
            command=self.cancel_edit
        )
        self.cancel_button.grid(row=0, column=1, padx=10, pady=5, sticky="ew")
    
    def cancel_edit(self):
        """إلغاء التعديل وإغلاق النافذة"""
        if self.edittoplevel and self.edittoplevel.winfo_exists():
            self.edittoplevel.destroy()
