import sys
import os


sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
from customtkinter import *
from project.Database.empyloes_database.clients import EmployeeManage
from .edit_worker import Editworker
from .view_worker import ViewWorker
from .Cheek_folder_worker.cheek_worker import CheekWorker,cheekdate

class cards:
    
    def __init__(self,search_entry,cards_container=None):
        self.cards_container = cards_container
        self.get_by_id = EmployeeManage()
        self.workerRoot = None  # سيتم تعيينه لاحقاً
        self.edit_worker = None  # لا تنشئه الآن
        self.view_worker_data = ViewWorker(self.workerRoot)
        self.cheek_data=cheekdate()
        self.cards_per_row = 5
        #البحث
        self.search_entry = search_entry
        
        
            

    def set_worker_root(self, workerRoot):
        self.workerRoot = workerRoot
        self.edit_worker = Editworker(self.workerRoot, refresh_callback=self.refresh_cards)
    
    def open_edit_toplevel(self, employee_data_id):
        """فتح نافذة تعديل الموظف"""
        if self.edit_worker is not None:
            self.employee_id = employee_data_id
            
            # استدعاء صفحة التعديل مع تمرير البيانات
            self.edit_worker.edit_page_client(employee_data=self.employee_id)
        else:
            print("خطأ: لم يتم تهيئة edit_worker")
    
    def delete_employee(self, employee_data):
        """حذف الموظف"""
        employee_id = employee_data[0]
        employee_name = employee_data[1]
        
        # تأكيد الحذف
        from tkinter import messagebox
        result = messagebox.askyesno("تأكيد الحذف", 
                                   f"هل أنت متأكد من حذف الموظف:\n{employee_name}؟\n\nهذا الإجراء لا يمكن التراجع عنه!")
        
        if result:
            try:
                print(f"حذف الموظف ID: {employee_id}, الاسم: {employee_name}")
                
                # هنا يجب استدعاء دالة الحذف من قاعدة البيانات
                self.get_by_id.delete_employee(employee_id)
                self.cheek_data.delete_pertintance(employee_id)
                
                # تحديث الكروت
                self.refresh_cards()
                
                messagebox.showinfo("تم الحذف", f"تم حذف الموظف {employee_name} بنجاح!")
                
            except Exception as e:
                print(f"خطأ في حذف الموظف: {e}")
                messagebox.showerror("خطأ", f"فشل في حذف الموظف: {e}")
    
    def ID_view_page_worker(self,employee_id):
        employee_id_value = employee_id[0]
        try:    
            view_worker = ViewWorker(self.workerRoot, employee_id_value)
            view_worker.setup_view_worker_window()
        except Exception as e:
            print(e)
            
    def open_cheek_window(self, employee_data):
        """فتح نافذة تسجيل الحضور والغياب"""
        employee_id = employee_data[0]  # الـ ID عادة في المؤشر الأول
        print(f"فتح صفحة تسجيل الحضور والغياب للموظف ID: {employee_id}")
        
        try:
            # إنشاء كائن من فئة CheekWorker
            cheek_worker = CheekWorker(self.workerRoot, employee_id)
            # إعداد نافذة تسجيل الحضور والغياب
            cheek_worker.setup_cheek_window()
        except Exception as e:
            print(f"خطأ في فتح نافذة تسجيل الحضور والغياب: {e}")

    def setup_cards(self):
        data = self.get_by_id.get_all_employees()
    
        for index, employee in enumerate(data):
            row = index // self.cards_per_row 
            col = index % self.cards_per_row
            self.card(employee, index, row, col)
    
    def card(self, employee_data, index, row, col):
        # إنشاء كارد واحد لكل موظف
        self.mainframe = CTkFrame(master=self.cards_container, fg_color='#f6f7fa', width=300, height=300, corner_radius=10)
        self.mainframe.grid(row=row, column=col, padx=10, pady=10)
        
        # تكوين الشبكة داخل الكارد
        self.mainframe.grid_columnconfigure(0, weight=1)
    

        # شريط الحالة
        status_frame = CTkFrame(self.mainframe, width=300, height=10, fg_color='#32CD32')
        status_frame.grid(row=0, column=0, sticky="ew", padx=10, pady=10)

        # إطار الاسم
        name_btn_frame = CTkFrame(self.mainframe, width=100, height=10, fg_color='#f6f7fa')
        name_btn_frame.grid(row=1, column=0, sticky="ew", padx=10, pady=10)
        name_btn_frame.grid_columnconfigure(0, weight=1)
        name_btn_frame.grid_columnconfigure(1, weight=1)

        # اسم الموظف
        labname = CTkLabel(name_btn_frame, text=f"الاسم: {employee_data[1]}", height=10, font=('arial', 20),text_color='#000000')
        labname.grid(row=0, column=0, padx=10, pady=5, sticky="w")

        work_lab=CTkLabel(name_btn_frame, text=employee_data[10], height=10, font=('arial', 10),text_color='#A9A9A9')
        work_lab.grid(row=1, column=0, padx=10, pady=5, sticky="w")

        # إطار معلومات العمل
        work_frame = CTkFrame(self.mainframe, width=200, height=50, fg_color='lightgray')
        work_frame.grid(row=2, column=0, sticky="ew", padx=10, pady=10)
        work_frame.grid_columnconfigure(0, weight=1)
        work_frame.grid_columnconfigure(1, weight=2)
        work_frame.grid_columnconfigure(2, weight=3)
        work_frame.grid_columnconfigure(3, weight=4)
        work_frame.grid_columnconfigure(4, weight=5)
        work_frame.grid_columnconfigure(5, weight=6)
        work_frame.grid_columnconfigure(6, weight=7)
        work_frame.grid_columnconfigure(7, weight=8)
        work_frame.grid_columnconfigure(8, weight=9)


        # قسم
        CTkLabel(work_frame, text=f'قسم',font=('arial', 13),text_color='#000000').grid(row=0, column=0, padx=5, pady=1, sticky="nw")
        worker_label = CTkLabel(work_frame, text=f'{employee_data[9]}', font=('arial', 10),text_color='#000000')
        worker_label.grid(row=0, column=1, padx=5,  sticky="nw")

        # الراتب
        CTkLabel(work_frame, text=f'الراتب:',font=('arial', 13),text_color='#000000').grid(row=2, column=0, padx=5, pady=1, sticky="nw")
        money_take = CTkLabel(work_frame, text=f'{employee_data[7] if len(employee_data) > 7 else "غير محدد"}$', font=('arial', 10),text_color='#000000')
        money_take.grid(row=2, column=1, padx=1, pady=1, sticky="nw")

        # إطار الهاتف
        phone_frame = CTkFrame(self.mainframe, width=200, height=50, fg_color='#f6f7fa')
        phone_frame.grid(row=3, column=0, sticky="ew", padx=10, pady=5)

        # رقم الهاتف
        phone_num = CTkLabel(phone_frame, text=f'الهاتف: {employee_data[2]}', height=10,text_color='#000000')
        phone_num.grid(row=0, column=0, padx=10, pady=10, sticky="w")
        #ازرار

        btns_frame = CTkFrame(self.mainframe,width=200, height=50, fg_color='#f6f7fa')
        btns_frame.grid(row=4, column=0, sticky="ew", padx=10)

        delete_button = CTkButton(btns_frame ,text="حذف", width=5, corner_radius=15 ,fg_color="#E30022",text_color="black",command=lambda: self.delete_employee(employee_data))
        delete_button.grid(row =0 ,column =0 ,pady=5)

        edit_button = CTkButton(btns_frame,text="تعديل",width=5 ,corner_radius=15 ,fg_color="#5A4FCF" ,text_color="black",command=lambda editID=employee_data[0]: self.open_edit_toplevel(employee_data_id=editID))
        edit_button.grid(row = 0,column =2,padx=5,pady=5)

        self.view_button = CTkButton(btns_frame,text="عرض",width=5 ,corner_radius=15 ,fg_color="#32CD32" ,text_color="black",command=lambda:self.ID_view_page_worker(employee_id=employee_data))
        self.view_button.grid(row = 0,column =3,padx=5,pady=5)

        self.cheek_button = CTkButton(btns_frame,text="تسجيل",width=5 ,corner_radius=15 ,fg_color="#36454F" ,text_color="black",command=lambda: self.open_cheek_window(employee_data))
        self.cheek_button.grid(row = 0,column =4,padx=5,pady=5)

    def search_for_workers(self,employee_data, event=None):
        
        get_data = self.search_entry.get()
        data = self.get_by_id.seach_employees(search_entry=get_data)

        for widget in self.cards_container.winfo_children():
            widget.destroy()

        # إعادة البناء
        for index, employeee in enumerate(data):
            row = index // self.cards_per_row
            col = index % self.cards_per_row
            self.card2(employeee, index, row, col)

    def card2(self,employee_data, index, row, col):
        # إنشاء كارد واحد لكل موظف
        self.mainframe = CTkFrame(master=self.cards_container, fg_color='#f6f7fa', width=300, height=300, corner_radius=10)
        self.mainframe.grid(row=row, column=col, padx=10, pady=10)
        
        # تكوين الشبكة داخل الكارد
        self.mainframe.grid_columnconfigure(0, weight=1)
    

        # شريط الحالة
        status_frame = CTkFrame(self.mainframe, width=300, height=10, fg_color='#32CD32')
        status_frame.grid(row=0, column=0, sticky="ew", padx=10, pady=10)

        # إطار الاسم
        name_btn_frame = CTkFrame(self.mainframe, width=100, height=10, fg_color='#f6f7fa')
        name_btn_frame.grid(row=1, column=0, sticky="ew", padx=10, pady=10)
        name_btn_frame.grid_columnconfigure(0, weight=1)
        name_btn_frame.grid_columnconfigure(1, weight=1)

        # اسم الموظف
        labname = CTkLabel(name_btn_frame, text=f"الاسم: {employee_data[1]}", height=10, font=('arial', 20),text_color='#000000')
        labname.grid(row=0, column=0, padx=10, pady=5, sticky="w")

        work_lab=CTkLabel(name_btn_frame, text=employee_data[4], height=10, font=('arial', 10),text_color='#A9A9A9')
        work_lab.grid(row=1, column=0, padx=10, pady=5, sticky="w")

        # إطار معلومات العمل
        work_frame = CTkFrame(self.mainframe, width=200, height=50, fg_color='lightgray')
        work_frame.grid(row=2, column=0, sticky="ew", padx=10, pady=10)
        work_frame.grid_columnconfigure(0, weight=1)
        work_frame.grid_columnconfigure(1, weight=2)
        work_frame.grid_columnconfigure(2, weight=3)
        work_frame.grid_columnconfigure(3, weight=4)
        work_frame.grid_columnconfigure(4, weight=5)
        work_frame.grid_columnconfigure(5, weight=6)
        work_frame.grid_columnconfigure(6, weight=7)
        work_frame.grid_columnconfigure(7, weight=8)
        work_frame.grid_columnconfigure(8, weight=9)


        # قسم
        CTkLabel(work_frame, text=f'قسم',font=('arial', 13),text_color='#000000').grid(row=0, column=0, padx=5, pady=1, sticky="nw")
        worker_label = CTkLabel(work_frame, text=f'{employee_data[3]}', font=('arial', 10),text_color='#000000')
        worker_label.grid(row=0, column=1, padx=5,  sticky="nw")

        # الراتب
        CTkLabel(work_frame, text=f'الراتب:',font=('arial', 13),text_color='#000000').grid(row=2, column=0, padx=5, pady=1, sticky="nw")
        money_take = CTkLabel(work_frame, text=f'{employee_data[5] if len(employee_data) > 4 else "غير محدد"}$', font=('arial', 10),text_color='#000000')
        money_take.grid(row=2, column=1, padx=1, pady=1, sticky="nw")

        # إطار الهاتف
        phone_frame = CTkFrame(self.mainframe, width=200, height=50, fg_color='#f6f7fa')
        phone_frame.grid(row=3, column=0, sticky="ew", padx=10, pady=5)

        # رقم الهاتف
        phone_num = CTkLabel(phone_frame, text=f'الهاتف: {employee_data[2]}', height=10,text_color='#000000')
        phone_num.grid(row=0, column=0, padx=10, pady=10, sticky="w")
        #ازرار

        btns_frame = CTkFrame(self.mainframe,width=200, height=50, fg_color='#f6f7fa')
        btns_frame.grid(row=4, column=0, sticky="ew", padx=10)

        delete_button = CTkButton(btns_frame ,text="حذف", width=5, corner_radius=15 ,fg_color="#E30022",text_color="black",command=lambda: self.delete_employee(employee_data))
        delete_button.grid(row =0 ,column =0 ,pady=5)

        edit_button = CTkButton(btns_frame,text="تعديل",width=5 ,corner_radius=15 ,fg_color="#5A4FCF" ,text_color="black",command=lambda editID=employee_data[0]: self.open_edit_toplevel(employee_data_id=editID))
        edit_button.grid(row = 0,column =2,padx=5,pady=5)

        self.view_button = CTkButton(btns_frame,text="عرض",width=5 ,corner_radius=15 ,fg_color="#32CD32" ,text_color="black",command=lambda:self.ID_view_page_worker(employee_id=employee_data))
        self.view_button.grid(row = 0,column =3,padx=5,pady=5)

        self.cheek_button = CTkButton(btns_frame,text="تسجيل",width=5 ,corner_radius=15 ,fg_color="#36454F" ,text_color="black",command=lambda: self.open_cheek_window(employee_data))
        self.cheek_button.grid(row = 0,column =4,padx=5,pady=5)



    def refresh_cards(self):
        if self.cards_container is None:
            print("error")
            return
        # حذف جميع الكروت القديمة
        for widget in self.cards_container.winfo_children():
            widget.destroy()
        # إعادة البناء
        self.setup_cards()   