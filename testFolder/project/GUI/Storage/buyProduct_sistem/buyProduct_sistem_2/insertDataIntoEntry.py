# من هنا نحدد مخزن يلي نبيه
from customtkinter import CTkFrame,CTkLabel,CTkButton,CTkScrollableFrame
from project.Database.storge_all_data.DataBaseOfStorge import storge_table
from tkinter import ttk
class MenuStorageForTheBuyingFrame:
    def __init__(self,frame,the_ent):
        self.root=frame
        self.Main_storage_frame= None

        self.inserted_ent = the_ent
        self.db = storge_table()
    def show_storage(self):
        self.Main_storage_frame = CTkFrame(self.root)
        self.Main_storage_frame.grid_columnconfigure((0,1),weight=1)
        self.Main_storage_frame.grid_rowconfigure(1,weight=1)
        self.Main_storage_frame.grid(row=12,column=0,columnspan=2,sticky='nsew')

        self.scrollable_frame = CTkScrollableFrame(self.Main_storage_frame)
        self.scrollable_frame.grid_columnconfigure((0,1,2,3,4),weight=1)
        self.scrollable_frame.grid(row=1,column=0,columnspan=2,sticky='nsew')
        self.show_storges_in_the_addProduct()
    def label(self):
        CTkLabel(self.scrollable_frame,text="اسم مخزون",font=("Arial",16)).grid(row=0,column=0,padx=5)
        CTkLabel(self.scrollable_frame,text="موقع",font=("Arial",16)).grid(row=0,column=1,padx=5)
        CTkLabel(self.scrollable_frame,text="مدير",font=("Arial",16)).grid(row=0,column=2,padx=5)
        CTkLabel(self.scrollable_frame,text="ملاحظات",font=("Arial",16)).grid(row=0,column=3,padx=5)
        ttk.Separator(self.scrollable_frame).grid(row=1,columnspan=10,sticky='ew')
    def show_storges_in_the_addProduct(self):
        data = self.db.reaid_the_data_in_storge()
        self.label()
        for i,datas in enumerate(data,start=1):
            row_ = i+2
            CTkLabel(self.scrollable_frame,text=f"{datas[1]}",font=("Arial",14)).grid(row=row_,column=0,pady=10)
            CTkLabel(self.scrollable_frame,text=f"{datas[2]}",font=("Arial",14)).grid(row=row_,column=1,pady=10)
            CTkLabel(self.scrollable_frame,text=f"{datas[3]}",font=("Arial",14)).grid(row=row_,column=2,pady=10)
            CTkLabel(self.scrollable_frame,text=f"{datas[4]}",font=("Arial",14)).grid(row=row_,column=3,pady=10)


            CTkButton(self.scrollable_frame,text="اضف",width=90,height=30,border_width=0,
                      fg_color="#FF9800",hover_color="#F57C00",text_color="black",corner_radius=10,command=lambda pid=datas[0]:self.inserted_ent(ID=pid)).grid(row=row_,column=5,padx=10)
        
    
    def hide_storage(self):
        if self.Main_storage_frame is not None:
            self.Main_storage_frame.destroy()
            self.Main_storage_frame=None

class SetupMenuStorageForTheBuyingFrame:
    def __init__(self,frame,ent):

        self.storage = MenuStorageForTheBuyingFrame(frame,ent)

    def setup_frame(self):
        try:
            if self.storage.Main_storage_frame is None:
                self.storage.show_storage()
            else:
                self.storage.hide_storage()
        except Exception as e:
            print(f"this in the show the menu storage {e}")
    def close_setup(self):
        self.storage.hide_storage()