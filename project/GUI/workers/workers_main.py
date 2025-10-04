import sys
import os
# إضافة مسار project إلى Python path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from customtkinter import *
from GUI.workers.add_worker import addingPageClient
from GUI.workers.cards import cards


class WorkersMainframe():
    def __init__(self,root):
        self.root = root
        
        self.workerRoot = None  # متغير لحفظ الفريم
        
       
        
        
    def show_worker_frame(self):
        """إظهار فريم الموظفين"""
    
        # إنشاء الفريم إذا لم يكن موجود
        self.workerRoot = CTkFrame(self.root, width=1300)

        #note: frames view
        self.frames_view()

        #note: labels view
        self.labels_view()

        #note: buttons view
        self.buttons_view()

        #note: entrys view
        self.entrys_view()

        # إنشاء مدير الكاردات وإضافة الموظفين
        # ملاحظة: الترتيب كان خاطئاً، فتم تمرير cards_container كـ search_entry مما جعل الحاوية None
        # يجب تمرير search_entry أولاً ثم cards_container بشكل صحيح
        self.cards_manager = cards(self.search_entry, cards_container=self.cards_container)
        self.cards_manager.set_worker_root(self.workerRoot)  # تمرير workerRoot
        self.cards_manager.setup_cards()
        
        # إنشاء صفحة إضافة الموظف مع دالة التحديث
        self.page1 = addingPageClient(self.workerRoot, refresh_callback=self.cards_manager.refresh_cards)

        
        self.workerRoot.pack(fill='both', expand=True )
        
       
    
    def hide_worker_frame(self):
        """إخفاء فريم الموظفين"""
        if self.workerRoot is not None:
            self.workerRoot.destroy()
            self.workerRoot = None
            print("تم إخفاء فريم الموظفين")

    def frames_view(self):
        #تصاميم فريمات 
        self.the_top_frame = CTkFrame(master=self.workerRoot,width=1300 ,height=60 ,fg_color="#6C5CE7" , corner_radius=15 )
        self.the_top_frame.pack(side='top' ,fill='x', pady=10 ,padx=20)

        self.manger_frame = CTkFrame(master=self.workerRoot,width=1300,height=60,fg_color="#F5F5F5",corner_radius=15,border_width=0,border_color="#6C5CE7")
        self.manger_frame.pack(side='top' , fill='x', pady=10 ,padx=20)

        self.scrollbar = CTkScrollableFrame(master=self.workerRoot , width=480 ,height=600)
        self.scrollbar.pack(side = 'top' ,fill='both',expand=True ,padx=20,pady=10)
        
        # إنشاء container frame للكروت داخل الـ scrollbar
        self.cards_container = CTkFrame(master=self.scrollbar, fg_color="transparent")
        self.cards_container.pack(fill='both', expand=True)
        
        # تكوين الشبكة للـ container
        for i in range(5):  # 5 أعمدة للكروت
            self.cards_container.grid_columnconfigure(i, weight=1)

    def buttons_view(self):
        self.add_new_worker_btn = CTkButton(master=self.manger_frame , text="اضافه", width=30, height=30,fg_color="#228B22",corner_radius=10 ,command=self.add_worker_command)
        self.add_new_worker_btn.pack(side='right' ,pady=10 , padx=25)
    
    def add_worker_command(self):
        """دالة لإضافة موظف جديد"""
        if self.page1:
            self.page1.add_page_client()
    
    def entrys_view(self):
        self.search_entry = CTkEntry(master=self.manger_frame, 
                                        placeholder_text="🔍   ابحث عن موظف...",
                                        font=("Arial", 15),
                                        text_color='black',
                                        border_width=1,
                                        border_color="#A9A9A9",
                                        fg_color="transparent",
                                        corner_radius=32,
                                        width=1000)
        self.search_entry.pack(side='left',pady=10 , padx=20)
        self.search_entry.bind("<KeyRelease>", lambda event: self.cards_manager.search_for_workers(event))

    def labels_view(self):
        #تصاميم عناصر الواجهة
        label_1 = CTkLabel(master=self.the_top_frame,text="فريق العمل",font=("Arial Bold", 18),text_color="#FFFFFF")
        label_1.place(x=40,y=15)

class open_close_workermain:
    def __init__(self,root):
        self.root = root
        # يجب تمرير root إلى WorkersMainframe لأنه مطلوب في المُنشئ
        self.workerRoot_ = WorkersMainframe(self.root)

    def open_worker(self):
        if self.workerRoot_.workerRoot is None:
            self.workerRoot_.show_worker_frame()
        else:
            self.workerRoot_.hide_worker_frame()
    def close_worker(self):
        if self.workerRoot_.workerRoot is not None:
            self.workerRoot_.hide_worker_frame()
    