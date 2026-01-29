from customtkinter import *
from project.Database.empyloes_database.clients import EmployeeManage

class ViewWorker:
    def __init__(self, workerRoot, employee_id=None):
 
        self.workerroot = workerRoot
        self.employee_id = employee_id
        
        # جلب بيانات الموظف من قاعدة البيانات
        if employee_id:
            try:
                employee_manager = EmployeeManage()
                self.employee_data = employee_manager.get_employee_by_id(employee_id)
                if not self.employee_data:
                    self.employee_data = ["غير محدد"] * 15
            except Exception as e:
                print(f"خطأ في جلب البيانات: {e}")
                self.employee_data = ["غير محدد"] * 15
        else:
            self.employee_data = ["فارغ", "فارغ", "فارغ", "فارغ", "فارغ", "فارغ", "فارغ", "فارغ", "فارغ", "فارغ", "فارغ", "فارغ", "فارغ", "فارغ", "فارغ"]

    def get_safe_data(self, index):
        """دالة آمنة للوصول لبيانات الموظف"""
        try:
            if self.employee_data and len(self.employee_data) > index:
                return str(self.employee_data[index]) if self.employee_data[index] is not None else "غير محدد"
            return "غير محدد"
        except:
            return "غير محدد"
    
    def setup_view_worker_window(self):
        self.view_worker_window = CTkToplevel(self.workerroot)
        self.view_worker_window.grid_columnconfigure(0, weight=1)
        self.view_worker_window.grid_columnconfigure(1, weight=1)
        
        #center window
        self.view_worker_window.attributes("-topmost", True)
        self.center_view_worker_window()
        #frames
        self.frame_view_worker()
        #labels
        self.i_dont_know_what_i_name_it()  # ✅ إضافة الدالة المفقودة
        self.personal_information_view_worker()
        self.personal_jope_type_view_worker()
        self.last_workers_view()
        
        
        # self.view_worker_window.mainloop()
    def center_add_window(self):
        """وضع نافذة الإضافة في المنتصف"""
        self.view_worker_window.update_idletasks()
        width, height = 500, 600
        screen_width = self.view_worker_window.winfo_screenwidth()
        screen_height = self.view_worker_window.winfo_screenheight()
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2
        self.view_worker_window.geometry(f"{width}x{height}+{x}+{y}")    
    def frame_view_worker(self):
        self.view_scrollbar = CTkScrollableFrame(master=self.view_worker_window , width=480 ,height=600)
        self.view_scrollbar.pack(side = 'top' ,fill='both',expand=True ,padx=20,pady=10)
        self.view_scrollbar.grid_columnconfigure(0, weight=1)
        self.view_scrollbar.grid_columnconfigure(1, weight=1)

        self.show_name_of_worker_frame = CTkFrame(self.view_scrollbar,fg_color="#5A4FCF" ,corner_radius=10)
        self.show_name_of_worker_frame.grid(row = 0 ,column=0,columnspan=2,sticky="ew",padx=10,pady=10)
        self.show_name_of_worker_frame.grid_columnconfigure(0, weight=1)
        self.show_name_of_worker_frame.grid_columnconfigure(1, weight=1)
        #personal information
        self.Personal_information_frame = CTkFrame(self.view_scrollbar,fg_color="#F7F8FA" ,corner_radius=10)
        self.Personal_information_frame.grid(row = 1 ,column=0,columnspan=2,sticky="ew",padx=10,pady=10)    
        self.Personal_information_frame.grid_columnconfigure(0, weight=1)
        self.Personal_information_frame.grid_columnconfigure(1, weight=1)
        #job information
        self.jope_information_frame = CTkFrame(self.view_scrollbar,fg_color="#F7F8FA" ,corner_radius=10)
        self.jope_information_frame.grid(row = 2 ,column=0,columnspan=2,sticky="ew",padx=10,pady=10)    
        self.jope_information_frame.grid_columnconfigure(0, weight=1)
        self.jope_information_frame.grid_columnconfigure(1, weight=1)
        #last
        self.last_information_frame = CTkFrame(self.view_scrollbar,fg_color="#F7F8FA" ,corner_radius=10)
        self.last_information_frame.grid(row = 3 ,column=0,columnspan=2,sticky="ew",padx=10,pady=10)    
        self.last_information_frame.grid_columnconfigure(0, weight=1)
        self.last_information_frame.grid_columnconfigure(1, weight=1)
    

    def i_dont_know_what_i_name_it(self):
        CTkLabel(self.show_name_of_worker_frame ,text="اسم الموظف" ,text_color="white",font=("Arial", 14)).grid(row=0,column=0,columnspan=2,sticky="w",pady=10 , padx=10)
        #note:========================================================================================================================
        CTkLabel(self.show_name_of_worker_frame ,text=self.get_safe_data(1) ,text_color="white",font=("Arial", 12)).grid(row=1,column=0,columnspan=2,sticky="w",pady=10 , padx=10)
        #note:=========================================================================================================================
    def personal_information_view_worker(self):
        
        #personal info label
        personal_info_label = CTkLabel(self.Personal_information_frame ,fg_color="#A9A9A9",text_color="black",font=("Arial", 14) ,corner_radius=10,text="معلومات شخصيه")
        personal_info_label.grid(row=0,column=0,columnspan=2,sticky="ew",pady=10 , padx=10)

        personal_phone_number_label = CTkLabel(self.Personal_information_frame ,text_color="black",font=("Arial", 14),text="رقم الهاتف")
        personal_phone_number_label.grid(row=1,column=0,sticky="w",padx=10)

        personal_phone_answr_number_label = CTkLabel(self.Personal_information_frame ,text_color="#990000",font=("Arial", 14),text=self.get_safe_data(2))
        personal_phone_answr_number_label.grid(row=2,column=0,sticky="w",padx=10)
        #note:==========================================================================================================================

        personal_email_label = CTkLabel(self.Personal_information_frame ,text_color="black",font=("Arial", 14),text="البريد الكتروني")
        personal_email_label.grid(row=1,column=1,padx=10)

        personal_email_answr_label = CTkLabel(self.Personal_information_frame ,text_color="#990000",font=("Arial", 14),text=self.get_safe_data(3))
        personal_email_answr_label.grid(row=2,column=1,padx=10)
        #note:=================================================================================================================================
        personal_address_label = CTkLabel(self.Personal_information_frame ,text_color="black",font=("Arial", 14),text="العنوان")
        personal_address_label.grid(row=3,column=0,padx=10,sticky="w")

        personal_anwer_address_label = CTkLabel(self.Personal_information_frame ,text_color="#990000",font=("Arial", 12),text=self.get_safe_data(4))
        personal_anwer_address_label.grid(row=4,column=0,padx=10,sticky="w")
        #note:===========================================================================================================================
        personal_gender_label = CTkLabel(self.Personal_information_frame ,text_color="black",font=("Arial", 14),text="الجنس")
        personal_gender_label.grid(row=3,column=1,padx=10)

        personal_answer_gender_label = CTkLabel(self.Personal_information_frame ,text_color="#990000",font=("Arial", 12),text=self.get_safe_data(5))
        personal_answer_gender_label.grid(row=4,column=1,padx=10)
        #note:============================================================================================================================

    def personal_jope_type_view_worker(self):
        #job information label
        personal_jope_label = CTkLabel(self.jope_information_frame ,fg_color="#A9A9A9",text_color="black",font=("Arial", 14),text="معلومات وظيفيه")
        personal_jope_label.grid(row=0,column=0,columnspan=2,sticky="ew",pady=10 , padx=10)

        personal_post_label = CTkLabel(self.jope_information_frame ,text_color="black",font=("Arial", 14),text="المنصب")
        personal_post_label.grid(row=1,column=0,padx=10,sticky="w")

        personal_post_answr_label = CTkLabel(self.jope_information_frame ,text_color="#990000",font=("Arial", 12),text=self.get_safe_data(10))
        personal_post_answr_label.grid(row=2,column=0,padx=10,sticky="w")
        #note:===============================================================================================

        personal_Department_label = CTkLabel(self.jope_information_frame ,text_color="black",font=("Arial", 14),text="القسم")
        personal_Department_label.grid(row=1,column=1,padx=10)

        personal_answer_Department_label = CTkLabel(self.jope_information_frame ,text_color="#990000",font=("Arial", 12),text=self.get_safe_data(9))
        personal_answer_Department_label.grid(row=2,column=1,padx=10)
        #note:====================================================================================================
        personal_jope_date_hire_label = CTkLabel(self.jope_information_frame ,text_color="black",font=("Arial", 14),text="تاريخ توظيف")
        personal_jope_date_hire_label.grid(row=3,column=0,padx=10,sticky="w")

        personal_jope_date_hire_label_answer = CTkLabel(self.jope_information_frame ,text_color="#990000",font=("Arial", 12),text=self.get_safe_data(8))
        personal_jope_date_hire_label_answer.grid(row=4,column=0,padx=10,sticky="w")

        personal_money_take_label = CTkLabel(self.jope_information_frame ,text_color="black",font=("Arial", 14),text="الراتب")
        personal_money_take_label.grid(row=3,column=1,padx=10)

        personal_money_take_label_answer = CTkLabel(self.jope_information_frame ,text_color="#990000",font=("Arial", 12),text=self.get_safe_data(7))
        personal_money_take_label_answer.grid(row=4,column=1,padx=10)

    def last_workers_view(self):
        last_information_label = CTkLabel(self.last_information_frame ,fg_color="#A9A9A9",text_color="black",font=("Arial", 14),text="اخر المعلومات")
        last_information_label.grid(row=0,column=0,columnspan=2,sticky="ew",pady=10 , padx=10)

        one=CTkLabel(self.last_information_frame ,text="تاريخ تحديث" ,text_color="black",font=("Arial", 14))
        one.grid(row=1,column=0,sticky="w",padx=10)

        tow=CTkLabel(self.last_information_frame ,text=self.get_safe_data(14) ,text_color="#990000",font=("Arial", 12))
        tow.grid(row=2,column=0,sticky="w",padx=10)

        three=CTkLabel(self.last_information_frame ,text="تاريخ انشاء" ,text_color="black",font=("Arial", 14))
        three.grid(row=1,column=1,padx=10)

        four=CTkLabel(self.last_information_frame ,text=self.get_safe_data(13) ,text_color="#990000",font=("Arial", 12))
        four.grid(row=2,column=1,padx=10)

        five=CTkLabel(self.last_information_frame ,text="رقم طوارئ" ,text_color="black",font=("Arial", 14))
        five.grid(row=4,column=0,padx=10,sticky="w")

        sex=CTkLabel(self.last_information_frame ,text=self.get_safe_data(12) ,text_color="#990000",font=("Arial", 12))
        sex.grid(row=5,column=0,padx=10,sticky="w")




    
        
    def center_view_worker_window(self):
        self.view_worker_window.update_idletasks()
        width, height = 500, 600
        screen_width = self.view_worker_window.winfo_screenwidth()
        screen_height = self.view_worker_window.winfo_screenheight()
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2
        self.view_worker_window.geometry(f"{width}x{height}+{x}+{y}")
        self.view_worker_window.title("معلومات الموظف")
