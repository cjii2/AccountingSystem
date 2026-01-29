import sys
import os
from datetime import datetime
from tkinter import messagebox

sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
from customtkinter import *
from project.Database.empyloes_database.clients import EmployeeManage
from project.Database.empyloes_database.cheekDatebase import cheekdate

class CheekWorker:
    def __init__(self ,workerRoot ,employee_id=None):
        self.workerRoot = workerRoot
        self.employee_id = employee_id
        self.employee_manager = EmployeeManage()
        self.cheek_manager = cheekdate()
        
        # إذا تم تمرير معرف الموظف، قم بجلب بياناته
        if employee_id:
            self.employee_data = self.employee_manager.get_employee_by_id(employee_id)
        else:
            self.employee_data = None
        
            
    def setup_cheek_window(self):
        """إعداد نافذة تسجيل الحضور والغياب"""
        # إنشاء نافذة جديدة
        self.cheek_window = CTkToplevel(self.workerRoot)
        self.cheek_window.title("تسجيل الحضور والغياب")
        self.cheek_window.attributes("-topmost", True)
        self.cheek_window.resizable(False, False)
        self.cheek_window.grid_columnconfigure(0 , weight=1)
        self.cheek_window.grid_columnconfigure(1 , weight=1)

        #هاذا لل فريمات CJ
        self.cheek_frame()
        #ليبل (تم)
        self.cheek_labels()
        #ازرار
        self.cheek_buttons()
        #مدخلات
        self.entrys_cheek()

        #اعدادات
        self.custem_the_frames()
        # self.cheek_window.mainloop()

    def sit_the_times(self,Value_satuts):
        self.cheek_manager.add_pertintance(employee_id=self.employee_id,
                                            status=Value_satuts,
                                            reason=self.reson1_entry.get()
                                            )
    
    def sit_the_sick_leave(self,Value_satuts):
        self.cheek_manager.add_pertintance(employee_id=self.employee_id,
                                            status=Value_satuts,
                                            reason=self.reson2_entry.get())
    def sit_the_early_late_all(self,Value_satuts):
        self.cheek_manager.add_pertintance(employee_id=self.employee_id,
                                                status=Value_satuts,
                                                reason=self.reson3_entry.get())

        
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
    def printing(self):
        print(f"this is for a days and thats it :{self.cheek_manager.math_persistent_type(employee_id=self.employee_id)}")
        print(f"here is for early and late and this is: {self.cheek_manager.math_persistent_type(employee_id=self.employee_id)}")
        
    def cheek_frame(self):
        self.info_of_worker = CTkFrame(self.cheek_window ,corner_radius=20 , fg_color="#6C757D")
        self.info_of_worker.grid(row=0 ,column=0 ,columnspan = 2, sticky ="ew",padx=10,pady=10)
        # (صناعة)هاذا لل غياب و دوام
        self.cheek_one = CTkFrame(self.cheek_window ,corner_radius=20 , fg_color="#6C757D")
        self.cheek_one.grid(row=1 ,column=0 , columnspan = 2 ,sticky ="ew",padx=10,pady=10)
        #صف ثاني
        self.cheek_tow = CTkFrame(self.cheek_window ,corner_radius=20 , fg_color="#6C757D")
        self.cheek_tow.grid(row=2 ,column=0 , columnspan = 2 ,sticky ="ew" ,pady=10 ,padx=10)
        #صف ثالث
        self.cheek_three = CTkFrame(self.cheek_window ,corner_radius=20 , fg_color="#6C757D")
        self.cheek_three.grid(row=3 ,column=0 , columnspan = 2 ,sticky ="ew" ,pady=10 ,padx=10)

    def cheek_labels(self):
        #معلومات شخص
        CTkLabel(self.info_of_worker , text="اسم الموظف",text_color="black" ,font=("Arial",13,"bold")).grid(row=0 ,column=0)
        CTkLabel(self.info_of_worker , text="وظيفة الشخص",text_color="black" ,font=("Arial",13,"bold")).grid(row=0 ,column=1)
        CTkLabel(self.info_of_worker , text="القسم",text_color="black" ,font=("Arial",13,"bold")).grid(row=0 ,column=2)

        CTkLabel(self.info_of_worker , text=self.employee_data[1],font=("Arial",13,"bold")).grid(row=1 ,column=0)
        CTkLabel(self.info_of_worker , text=self.employee_data[10],font=("Arial",13,"bold")).grid(row=1 ,column=1)
        CTkLabel(self.info_of_worker , text=self.employee_data[9],font=("Arial",13,"bold")).grid(row=1 ,column=2)
        
        #(برنامج)عنوان مكان 
        CTkLabel(self.cheek_one , text="غياب و حضور" ,width=140,height=30 , font=("Arial",13,"bold"),text_color="white").grid(row=0 ,column=1 )
        CTkLabel(self.cheek_tow , text="انواع العطل" ,width=140,height=30 , font=("Arial",13,"bold"),text_color="white").grid(row=0 ,column=1 )
        CTkLabel(self.cheek_three , text="انواع دوام" ,width=140,height=30 , font=("Arial",13,"bold"),text_color="white").grid(row=0 ,column=1,pady =10,columnspan=2 )

    def cheek_buttons(self):
        self.persistent_button = CTkButton(self.cheek_one ,text="حضور", width=150 , height=30 ,corner_radius=20 ,command=lambda:self.sit_the_times("حضور"))
        self.persistent_button.grid(row=1 , column = 0 ,pady=5 )
        
        self.print_work = CTkButton(self.cheek_one , text="طباعه" ,width=150 , height=30 ,corner_radius=20 ,command=self.printing)
        self.print_work.grid(row=1 , column = 1 ,pady=5)

        self.absence_button = CTkButton(self.cheek_one ,text="غياب", width=150 , height=30 ,corner_radius=20 ,command=lambda:self.sit_the_times("غياب"))
        self.absence_button.grid(row=1 , column = 2 ,pady=5 )

        #(من)انواع العطل
    
        self.sick_leave = CTkButton(self.cheek_tow,text="عطله مرضيه", width=150 , height=30 ,corner_radius=20,font=("Arial",13,"bold") ,command=lambda:self.sit_the_sick_leave("عطله مرضيه"))
        self.sick_leave.grid(row=1 , column=0,pady=10)

        self.work_leave = CTkButton(self.cheek_tow,text="عطلة عمل", width=150 , height=30 ,corner_radius=20,font=("Arial",13,"bold"),command=lambda:self.sit_the_sick_leave("عطلة عمل"))
        self.work_leave.grid(row=1 , column=1,pady=10)

        self.holiday = CTkButton(self.cheek_tow,text="عطله رسميه", width=150 , height=30 ,corner_radius=20,font=("Arial",13,"bold"),command=lambda:self.sit_the_sick_leave("عطله رسميه"))
        self.holiday.grid(row=1 , column=2,pady=10)

        #انواع قدوم للدوام

        self.late_work = CTkButton(self.cheek_three ,text="متاخر" ,font=("Arial",13,"bold"),width=100 , height=30 ,corner_radius=20,command=lambda:self.sit_the_early_late_all("متاخر"))
        self.late_work.grid(row= 1, column=0 ,padx=22,pady=10)

        self.intime_work = CTkButton(self.cheek_three ,text="مبكر",font=("Arial",13,"bold") ,width=100 , height=30 ,corner_radius=20,command=lambda:self.sit_the_early_late_all("مبكر"))
        self.intime_work.grid(row= 1, column=1,padx=22,pady=10)

        self.late_out_work = CTkButton(self.cheek_three ,text="خروج متاخر" ,font=("Arial",13,"bold"),width=100 , height=30 ,corner_radius=20,command=lambda:self.sit_the_early_late_all("خروج متاخر"))
        self.late_out_work.grid(row= 1, column=2,padx=22,pady=10)

        self.intime_in_work = CTkButton(self.cheek_three ,text="خروج مبكر" ,font=("Arial",13,"bold"),width=100 , height=30 ,corner_radius=20,command=lambda:self.sit_the_early_late_all("خروج مبكر"))
        self.intime_in_work.grid(row= 1, column=3,padx=22 ,pady=10)

    def entrys_cheek(self):
        self.reson1_entry = CTkEntry(self.cheek_one ,placeholder_text="سبب الغياب",font=("Arial",13,"bold"),width=200 ,height=30 ,corner_radius=20)
        self.reson1_entry.grid(row=2 ,column=1,pady=5)

        self.reson2_entry = CTkEntry(self.cheek_tow ,placeholder_text="سبب عطله",font=("Arial",13,"bold"),width=200 ,height=30 ,corner_radius=20)
        self.reson2_entry.grid(row=2 ,column=1,pady=5)

        self.reson3_entry = CTkEntry(self.cheek_three ,placeholder_text="سبب",font=("Arial",13,"bold"),width=200 ,height=30 ,corner_radius=20)
        self.reson3_entry.grid(row=2 ,column=1,columnspan=2,pady=5)
    def custem_the_frames(self):
        self.cheek_one.grid_columnconfigure(0,weight=1)
        self.cheek_one.grid_columnconfigure(1,weight=1)
        self.cheek_one.grid_columnconfigure(2,weight=1)

        #(احمد عبدالستار)صف ثاني
        self.cheek_tow.grid_columnconfigure(0,weight=1)
        self.cheek_tow.grid_columnconfigure(1,weight=1)
        self.cheek_tow.grid_columnconfigure(2,weight=1)
        #صف معلومات شخصيه
        self.info_of_worker.grid_columnconfigure(0,weight=1)
        self.info_of_worker.grid_columnconfigure(1,weight=1)
        self.info_of_worker.grid_columnconfigure(2,weight=1)
    
    def center_worker_window(self):
        self.cheek_window.update_idletasks()
        width, height = 600, 600  # حجم أصغر وأكثر تنظيماً
        screen_width = self.cheek_window.winfo_screenwidth()
        screen_height = self.cheek_window.winfo_screenheight()
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2
        self.cheek_window.geometry(f"{width}x{height}+{x}+{y}")
        self.cheek_window.title("تسجيل حضور")
# if __name__ == '__main__':
    # app = CheekWorker()