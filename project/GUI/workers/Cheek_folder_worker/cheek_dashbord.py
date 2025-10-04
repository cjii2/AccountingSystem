from customtkinter import CTkFrame ,CTkLabel,CTkScrollableFrame,CTkEntry,CTkButton,CTkComboBox
from tkinter import ttk
from project.Database.empyloes_database.cheekDatebase import cheekdate
from project.Database.empyloes_database.clients import EmployeeManage

class CheekDashbord:
    def __init__(self, root ):
        self.root = root
        self.main_cheek_frame=None
        self.db = cheekdate()
        self.pe = EmployeeManage()
    def setup_widgets(self):
        self.main_cheek_frame = CTkFrame(self.root)
        self.main_cheek_frame.pack(fill="both", expand=True)
        
        self.frame_cheek_dashboard()

        self.scrollable_frame_cheek_dashboard = CTkScrollableFrame(self.main_cheek_frame,height=100)
        self.scrollable_frame_cheek_dashboard.pack(side ='top' ,fill="both", expand=True ,padx=5,pady=5)
        self.scrollable_frame_cheek_dashboard.grid_columnconfigure(0, weight=1)
        self.scrollable_frame_cheek_dashboard.grid_columnconfigure(1, weight=1)
        self.scrollable_frame_cheek_dashboard.grid_columnconfigure(2, weight=1)
        self.scrollable_frame_cheek_dashboard.grid_columnconfigure(3, weight=1)
        self.labels_cheek_dashboard()
        self.entry_cheek_dashboard()

    def close(self):
        if self.main_cheek_frame is not None:
            self.main_cheek_frame.destroy()
            self.main_cheek_frame = None
    #هنا انشاء كامل ملحقات مدخلات الى اخره

    def frame_cheek_dashboard(self):
        self.info_frame = CTkFrame(self.main_cheek_frame,width=400, height=80 )
        self.info_frame.pack(side='top', fill="x" ,padx=5,pady=5)
    def labels_cheek_dashboard(self):
        CTkLabel(self.scrollable_frame_cheek_dashboard,text="الاسم" ,font=("arial" ,13)).grid(row=0 , column=0 ,sticky='ew' ,pady=5,padx=5)
        CTkLabel(self.scrollable_frame_cheek_dashboard,text="تاريخ تسجيل",font=("arial" ,13)).grid(row=0 , column=1 ,sticky='ew' ,pady=5,padx=5)
        CTkLabel(self.scrollable_frame_cheek_dashboard,text="حاله",font=("arial" ,13)).grid(row=0 , column=2 ,sticky='ew' ,pady=5,padx=5)
        CTkLabel(self.scrollable_frame_cheek_dashboard,text="سبب",font=("arial" ,13)).grid(row=0 , column=3 ,sticky='ew' ,pady=5,padx=5)


        ttk.Separator(self.scrollable_frame_cheek_dashboard, orient='horizontal').grid(row=1,column=0 ,columnspan=16 ,sticky='ew')
        headers = self.db.math_persistent_type()
        # 0=full_name
        # 2=status_time
        # 1=status
        # 3=reason
        for i, header in enumerate(headers, start=1):
            row_num = i + 2
            CTkLabel(self.scrollable_frame_cheek_dashboard, text=header[0], font=("Arial", 12)).grid(row=row_num, column=0, sticky='ew')
            CTkLabel(self.scrollable_frame_cheek_dashboard, text=header[2], font=("Arial", 12)).grid(row=row_num, column=1, sticky='ew')
            CTkLabel(self.scrollable_frame_cheek_dashboard, text=header[1], font=("Arial", 12)).grid(row=row_num, column=2, sticky='ew')
            CTkLabel(self.scrollable_frame_cheek_dashboard, text=header[3], font=("Arial", 12)).grid(row=row_num, column=3, sticky='ew')
           
                

    def entry_cheek_dashboard(self):
        self.search_entry = CTkEntry(self.info_frame,placeholder_text="...البحث" ,width=500)
        self.search_entry.grid(row=0 ,column=0 ,pady=20 ,padx=10)
        self.search_entry.bind("<KeyRelease>", lambda event: self.search())


    def search(self, event=None):
        search_query = self.search_entry.get()

        headers=self.pe.search_query(search_entry=search_query)
        # headers = self.db.math_persistent_type()
       

        # إزالة كل ما كان موجود مسبقاً
        for child in self.scrollable_frame_cheek_dashboard.winfo_children():
            child.destroy()

        # عرض الـ headers
        CTkLabel(self.scrollable_frame_cheek_dashboard, text="الاسم", font=("Arial", 13)).grid(row=0, column=0, sticky='ew', padx=5, pady=5)
        CTkLabel(self.scrollable_frame_cheek_dashboard, text="تاريخ تسجيل", font=("Arial", 13)).grid(row=0, column=1, sticky='ew', padx=5, pady=5)
        CTkLabel(self.scrollable_frame_cheek_dashboard, text="حاله", font=("Arial", 13)).grid(row=0, column=2, sticky='ew', padx=5, pady=5)
        CTkLabel(self.scrollable_frame_cheek_dashboard, text="سبب", font=("Arial", 13)).grid(row=0, column=3, sticky='ew', padx=5, pady=5)
        ttk.Separator(self.scrollable_frame_cheek_dashboard, orient='horizontal').grid(row=1,column=0 ,columnspan=16 ,sticky='ew')

        # عرض النتائج مع فلترة البحث
        for i,header in enumerate(headers ,start=1):
            row_i = i + 2
            # 3 =name
            # 2=time
            # 1=reason
            # 0=status
            ttk.Separator(self.scrollable_frame_cheek_dashboard, orient='horizontal').grid(row=1,column=0 ,columnspan=16 ,sticky='ew')
            CTkLabel(self.scrollable_frame_cheek_dashboard, text=header[3], font=("Arial", 12)).grid(row=row_i, column=0, sticky='ew')
            CTkLabel(self.scrollable_frame_cheek_dashboard, text=header[2], font=("Arial", 12)).grid(row=row_i, column=1, sticky='ew')
            CTkLabel(self.scrollable_frame_cheek_dashboard, text=header[0], font=("Arial", 12)).grid(row=row_i, column=2, sticky='ew')
            CTkLabel(self.scrollable_frame_cheek_dashboard, text=header[1], font=("Arial", 12)).grid(row=row_i, column=3, sticky='ew')
            
        
class MainApp:
    def __init__(self, root):
        self.root = root
        # ✨ ننشئ CheekDashbord مرة وحدة فقط
        self.cheek_worker_dashbord = CheekDashbord(self.root)

    def setup_the_frame(self):
        try:
            if self.cheek_worker_dashbord.main_cheek_frame is None:
                self.cheek_worker_dashbord.setup_widgets()
            else:
                self.cheek_worker_dashbord.close()
        except Exception as e:
            print(e)
    
    def close_frame(self):
        if self.cheek_worker_dashbord.main_cheek_frame is not None:
            self.cheek_worker_dashbord.close()

