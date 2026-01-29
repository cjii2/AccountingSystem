from customtkinter import *
from tkinter import *
from tkinter import ttk
from pages import pages
from GUI.workers.workers_main import WorkersMainframe
from ..workers.Cheek_folder_worker.cheek_dashbord import CheekDashbord
class Dashboard():
    def __init__(self):
        self.root = CTk()
        set_appearance_mode("dark")

        self.root.title("Dashboard")
        #اعداد برنامج باي شي لازم نوصله فيه
        self.workers_frame = WorkersMainframe(self.root)  # أو النافذة المناسبة
        self.cheek_dashbord = CheekDashbord(self.root)

        self.pages = pages(self.root)
        
        #تثبيت شاشه بل نص
        self.center_main_window()
        #الشريط المتحرك لعرض البيانات
        self.scrollable_frame()
        #labels/buttons
        self.labels()
        self.buttons()
        self.root.mainloop()

    def buttons(self):
        self.home_button = CTkButton(master=self.frame,width=130 ,fg_color="transparent",text="الرئيسية",hover_color="#6D6D6D",font=('Arial',13,'bold'), command=lambda: print("home"))
        self.home_button.grid(sticky='e' ,column=0,row=1 , pady=5)

        self.Reports_btn=CTkButton(master=self.frame,width=130 ,fg_color="transparent",text="التقارير",hover_color="#6D6D6D",font=('Arial',13,'bold'),command=lambda: print("Reports") )
        self.Reports_btn.grid(sticky='e' ,column=0, row=2 , pady=5)

        self.stutes_btn=CTkButton(master=self.frame,width=130 ,fg_color="transparent",text="الاحصائيات",hover_color="#6D6D6D",font=('Arial',13,'bold') ,command=lambda: print("stutes"))
        self.stutes_btn.grid(sticky='e' ,column=0, row=3 , pady=5)

        ttk.Separator(self.frame, orient='horizontal').grid(column=0 , row=4, sticky="ew" ,padx=5)

        self.listof_customer_btn=CTkButton(master=self.frame,width=130 ,fg_color="transparent",text="العملاء قائمة",hover_color="#6D6D6D",font=('Arial',13,'bold') ,command=lambda: print("list of customer"))
        self.listof_customer_btn.grid(sticky='e' ,column=0, row=6 , pady=5)

        self.Invoices_customer_btn=CTkButton(master=self.frame,width=130 ,fg_color="transparent",text="العملاء فواتير",hover_color="#6D6D6D",font=('Arial',13,'bold') ,command=lambda: print("Invoices customer"))
        self.Invoices_customer_btn.grid(sticky='e' ,column=0, row=7 , pady=5)

        self.payments_btn=CTkButton(master=self.frame,width=130 ,fg_color="transparent",text="العملاء مدفوعات",hover_color="#6D6D6D" ,font=('Arial',13,'bold'),command=lambda: print("payments"))
        self.payments_btn.grid(sticky='e' ,column=0, row=8 , pady=5)

        self.depts_btn=CTkButton(master=self.frame,width=130 ,fg_color="transparent",text="العملاء ديون",hover_color="#6D6D6D",font=('Arial',13,'bold') ,command=lambda: print("depts"))
        self.depts_btn.grid(sticky='e' ,column=0, row=9 , pady=5)

        ttk.Separator(self.frame, orient='horizontal').grid(column=0 , row=10, sticky="ew" ,padx=5)

        self.list_of_employees_btn=CTkButton(master=self.frame,width=130 ,fg_color="transparent",text="الموظفين قائمة",hover_color="#6D6D6D" ,command=self.pages.setup_worker_frame)
        self.list_of_employees_btn.grid(sticky='e' ,column=0, row=12 , pady=5)

        self.invoices_employee_btn=CTkButton(master=self.frame,width=130 ,fg_color="transparent",text="الموظفين رواتب",hover_color="#6D6D6D",font=('Arial',13,'bold') ,command=lambda: print("invoices employee"))
        self.invoices_employee_btn.grid(sticky='e' ,column=0, row=13 , pady=5)

        self.payments_employee_btn=CTkButton(master=self.frame,width=130 ,fg_color="transparent",text="الغياب و حضور",hover_color="#6D6D6D",font=('Arial',13,'bold') ,command=self.pages.show_cheek_frame)
        self.payments_employee_btn.grid(sticky='e' ,column=0, row=14 , pady=5)

        self.vote_employee_btn=CTkButton(master=self.frame,width=130 ,fg_color="transparent",text="التقيمات",hover_color="#6D6D6D" ,font=('Arial',13,'bold'),command=lambda: print("depts employee"))
        self.vote_employee_btn.grid(sticky='e' ,column=0, row=15 , pady=5)

        ttk.Separator(self.frame, orient='horizontal').grid(column=0 , row=16, sticky="ew" ,padx=5)

        self.items_btn=CTkButton(master=self.frame,width=130 ,fg_color="transparent",text="المخزن",hover_color="#6D6D6D" ,command= self.pages.show_storge_frame)
        self.items_btn.grid(sticky='e' ,column=0, row=18 , pady=5)

        self.storage_manger = CTkButton(master=self.frame,width=130 ,fg_color="transparent",text="ادارة المخزن",hover_color="#6D6D6D" ,font=('Arial',13,'bold'),command=self.pages.setup_storage_frame_manger)
        self.storage_manger.grid(sticky='e' ,column=0, row=19 , pady=5)

        self.reports_buys_btn=CTkButton(master=self.frame,width=130 ,fg_color="transparent",text="بيع",hover_color="#6D6D6D" ,font=('Arial',13,'bold'),command=self.pages.show_seller_page)
        self.reports_buys_btn.grid(sticky='e' ,column=0, row=20 , pady=5)

        self.reports_sells_btn=CTkButton(master=self.frame,width=130 ,fg_color="transparent",text="شراء",hover_color="#6D6D6D",font=('Arial',13,'bold') ,command=self.pages.show_buying_product_sistem)
        self.reports_sells_btn.grid(sticky='e' ,column=0, row=21 , pady=5)

        # self.debtButton = CTkButton(master=self.frame,width=130 ,fg_color="transparent",text="ديون بضاعه",hover_color="#6D6D6D",font=('Arial',13,'bold') ,command=self.pages.Setup_debt_buyed_products)
        # self.debtButton.grid(sticky='e' ,column=0, row=22 , pady=5)

        self.reports_reports_btn=CTkButton(master=self.frame,width=130 ,fg_color="transparent",text="تقارير",hover_color="#6D6D6D" ,font=('Arial',13,'bold'),command=lambda: print("reports buys"))
        self.reports_reports_btn.grid(sticky='e' ,column=0, row=23 , pady=5)

    def labels(self):
        CTkLabel(master=self.frame, text="لوحة التحكم" ,width=60 ,font=('Arial',15,'bold') ,text_color="#DAA520" ).grid(sticky='e' ,row=0,column=0,padx=10 ,pady=10)
        CTkLabel(master=self.frame,text="ادارة عملاء" ,width=60 ,text_color="#DAA520" ,font=('Arial',15,'bold')).grid(sticky='e' ,row=5,column=0,padx=10,pady=10)
        CTkLabel(master=self.frame,text="ادارة مواظفين" ,width=60 ,text_color="#DAA520" ,font=('Arial',15,'bold')).grid(sticky='e' ,row=11,column=0,padx=10,pady=10)
        CTkLabel(master=self.frame,text="ادارة مخزون" ,width=60 ,text_color="#DAA520" ,font=('Arial',15,'bold')).grid(sticky='e' ,row=17,column=0,padx=10,pady=10)
        
    def scrollable_frame(self):
        
        self.frame = CTkScrollableFrame(master=self.root ,width=130 ,fg_color='#46474a')
        self.frame.pack(side="right" ,fill='y' )
    
    def center_main_window(self):
        """وضع نافذة الإضافة في المنتصف"""
        self.root.update_idletasks()
        width, height = 1600, 800
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2
        self.root.geometry(f"{width}x{height}+{x}+{y}")


        