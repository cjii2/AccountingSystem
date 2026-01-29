from customtkinter import CTkFrame,CTkLabel,CTkButton,CTkScrollableFrame
from ....Database.storge_all_data.DataBaseOfStorge import storge_table
from .editStorge import EditStorage
from .deleteStorge import deleteStorge
from .SelectProduct import SelectProduct
from tkinter import ttk

class ViewStorages:
    def __init__(self,root):
        self.root=root
        self.Main_storage_frame= None
        self.editStorge = EditStorage(self.Main_storage_frame)
        self.selectProduct = SelectProduct(self.Main_storage_frame)
        self.deleteStorge = deleteStorge()
        self.db = storge_table()
        
    def show_storage(self):
        self.Main_storage_frame = CTkFrame(self.root)
        self.Main_storage_frame.grid_columnconfigure((0,1),weight=1)
        self.Main_storage_frame.grid_rowconfigure(1,weight=1)
        self.Main_storage_frame.pack(fill="both",expand=True)

        btns_labels_frame = CTkFrame(self.Main_storage_frame,height=200)
        btns_labels_frame.grid(row=0,column=0,columnspan=2,pady=10,sticky='ew')

        self.scrollable_frame = CTkScrollableFrame(self.Main_storage_frame)
        self.scrollable_frame.grid_columnconfigure((0,1,2,3,4),weight=1)
        self.scrollable_frame.grid(row=1,column=0,columnspan=2,sticky='nsew')
        self.show_product_in_the_Main_storage()
    def edit_btn(self,ID_):
        self.editStorge.setupEditStorageWindow()
        self.editStorge.insertDataIntoEntry(ID=ID_)
        self.UpdateWidget()
    def deleteBtn(self,ID_):
        self.deleteStorge.deleteStorgeDef(ID_)
        self.UpdateWidget()
    def setupUI(self,ID):
        self.selectProduct.setupUi(ID=ID)
    def label(self):
        CTkLabel(self.scrollable_frame,text="اسم مخزون",font=("Arial",16)).grid(row=0,column=0,padx=5)
        CTkLabel(self.scrollable_frame,text="موقع",font=("Arial",16)).grid(row=0,column=1,padx=5)
        CTkLabel(self.scrollable_frame,text="مدير",font=("Arial",16)).grid(row=0,column=2,padx=5)
        CTkLabel(self.scrollable_frame,text="ملاحظات",font=("Arial",16)).grid(row=0,column=3,padx=5)
        CTkLabel(self.scrollable_frame,text="تاريخ انشاء",font=("Arial",16)).grid(row=0,column=4,padx=5)
        ttk.Separator(self.scrollable_frame).grid(row=1,columnspan=10,sticky='ew')
    def show_product_in_the_Main_storage(self):
        data = self.db.reaid_the_data_in_storge()
        self.label()
        for i,datas in enumerate(data,start=1):
            row_ = i+2
            CTkLabel(self.scrollable_frame,text=f"{datas[1]}",font=("Arial",14)).grid(row=row_,column=0,pady=10)
            CTkLabel(self.scrollable_frame,text=f"{datas[2]}",font=("Arial",14)).grid(row=row_,column=1,pady=10)
            CTkLabel(self.scrollable_frame,text=f"{datas[3]}",font=("Arial",14)).grid(row=row_,column=2,pady=10)
            CTkLabel(self.scrollable_frame,text=f"{datas[4]}",font=("Arial",14)).grid(row=row_,column=3,pady=10)
            CTkLabel(self.scrollable_frame,text=f"{datas[5]}",font=("Arial",14)).grid(row=row_,column=4,pady=10)

            CTkButton(self.scrollable_frame,text="اضف منتج",font=("Arail",10),width=90,height=30,border_width=0
                      ,fg_color="#32CD32",hover_color="dark green",text_color="black",corner_radius=10,command=lambda pid=datas[0]:self.setupUI(ID=pid)).grid(row=row_,column=5,padx=10)
            
            CTkButton(self.scrollable_frame,text="تعديل",width=90,height=30,border_width=0,
                      fg_color="#FF9800",hover_color="#F57C00",text_color="black",corner_radius=10,command=lambda pid=datas[0]:self.edit_btn(ID_=pid)).grid(row=row_,column=6,padx=10)
            
            CTkButton(self.scrollable_frame,text="حذف",width=90,height=30,border_width=0,
                      fg_color="#ff0000",hover_color="#cc0000",text_color="black",corner_radius=10,command=lambda pid=datas[0]:self.deleteBtn(ID_=pid)).grid(row=row_,column=7,padx=10)
        
    def UpdateWidget(self):
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
        self.show_product_in_the_Main_storage()
    def hide_storage(self):
        if self.Main_storage_frame is not None:
            self.Main_storage_frame.destroy()
            self.Main_storage_frame=None

class SetupStorage:
    def __init__(self,root):
        self.root=root
        self.storage = ViewStorages(root)

    def setup_frame(self):
        try:
            if self.storage.Main_storage_frame is None:
                self.storage.show_storage()
            else:
                self.storage.hide_storage()
        except Exception as e:
            print(f"this in the view storage {e}")
    def close_setup(self):
        self.storage.hide_storage()
        
