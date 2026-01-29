from customtkinter import CTkFrame ,CTkButton,CTkLabel,CTkScrollableFrame,CTkEntry,CTkComboBox
from tkinter import ttk,messagebox
from .add_product import AddProductWindow
from project.Database.storge_all_data.DataBaseOfStorge import materials_manage_add_tables
from project.Database.storge_all_data.DataBaseOfStorge import storge_table
from .edit_product import EditProductWindow
from ..storage_manger.add_now_storge import AddNowStorge
from project.Database.storge_all_data.cheek_product import cheek_product
from project.GUI.Storage.productDebtManger.PageOfDebtManger import SetupProductDebtManager,PageOfDebtManger


class storge_view:
    def __init__(self,root):
        self.root = root
        self.main_storge_frame = None
        # Delay window initializations until frame is created
        self.setup_add_window = None
        self.setup_edit_window = None
        self.add_storge_toplevel = None
        # self.changeStorgeMode = None
        self.scrollbar_frame = None
        self.table = storge_table()
        self.database = materials_manage_add_tables()
        self.checkProduct = cheek_product()
        
    def delete_product(self, product_id):
        # self.product_data = product_id[0]
        if messagebox.askyesno("حذف","هل تريد حذف هذا المنتج") == False:
            return
            
        self.database.delete_product(product_id=product_id)
        self.refresh_table()

    def edit_product(self,product_data):
        # Ensure edit window is initialized with current frame and refresh callback
        if self.setup_edit_window is None:
            self.setup_edit_window = EditProductWindow(self.main_storge_frame, refresh_table=self.refresh_table)
        self.setup_edit_window.show_edit_window(product_data=product_data)
    def add_now_storge_sistem_def(self):
        # Ensure edit window is initialized with current frame and refresh callback
        if self.add_now_storge_sistem is None:
            self.add_now_storge_sistem = AddNowStorge(self.main_storge_frame)
        self.add_now_storge_sistem.setup_addnowstorge()
       
    def changeMode(self):
        if self.debtpage2.scrollableFrame is None:
            self.closeProductFrame()
            self.debtpage2.showPage()
            self.changeStorgeMode.configure(text="عرض منتجات")
        elif self.debtpage2.scrollableFrame is not None:
            self.debtpage2.hidePage()
            self.ProductFrameNormal()
            self.changeStorgeMode.configure(text="عرض منتجات مشتراه بل دين")
    def ProductFrameNormal(self):
        if self.scrollbar_frame is None:
            self.scrollbar_frame = CTkScrollableFrame(self.main_storge_frame)
            self.scrollbar_frame.grid(row=1,column=0,columnspan=2,rowspan=2,sticky='nsew')
            self.scrollbar_frame.grid_columnconfigure((0,1,2,3,4,5,6,7,8,9) ,weight=1)
            self.labels()
            self.show_prodect()
        else:
            self.scrollbar_frame.destroy()
            self.scrollbar_frame = None
    def closeProductFrame(self):
        self.scrollbar_frame.destroy()
        self.scrollbar_frame=None

    def setup_storge_frame(self):
        self.main_storge_frame = CTkFrame(self.root)
        self.main_storge_frame.pack(fill="both" ,expand=True)
        self.main_storge_frame.grid_columnconfigure((0,1),weight=1)
        self.main_storge_frame.grid_rowconfigure(1,weight=1)
        self.debtpage = SetupProductDebtManager(frame=self.main_storge_frame)
        self.debtpage2 = PageOfDebtManger(frame=self.main_storge_frame)

        # Initialize windows now that main_storge_frame exists
        self.setup_add_window = AddProductWindow(self.main_storge_frame, refresh_table=self.refresh_table)
        self.setup_edit_window = EditProductWindow(self.main_storge_frame, refresh_table=self.refresh_table)
        self.add_now_storge_sistem = AddNowStorge(self.main_storge_frame)
        # self.checkProduct.check_product()
        self.storge_frame()
        self.ProductFrameNormal()
        self.frame_grid_row_()


    def storge_frame(self):
        self.frame_for_button_label = CTkFrame(self.main_storge_frame,height=100)
        self.frame_for_button_label.grid(row=0,column=0,columnspan=2,sticky='ew')

        
        #btn
        self.add_btn = CTkButton(self.frame_for_button_label ,text="اضافة منتج جديد" ,text_color="black" ,fg_color="#32CD32",hover_color="dark green",font=("Arial",13) ,command=self.setup_add_window.show_add_window)
        self.add_btn.grid(row=1,column=2 ,padx=20 , pady=10)

        self.add_now_storge = CTkButton(self.frame_for_button_label,text="اضافة مخزن جديد" ,text_color="black" ,fg_color="#FF9800",hover_color="#F57C00",font=("Arial",13),command=self.add_now_storge_sistem_def)
        self.add_now_storge.grid(row=1,column=3 ,padx=20 , pady=10)

        self.changeStorgeMode = CTkButton(self.frame_for_button_label,text="عرض منتجات مشتراه بل دين",text_color="black",fg_color="#FF9800",hover_color="#F57C00",font=("Arial",13),command=self.changeMode)
        self.changeStorgeMode.grid(row=1,column=4 ,padx=20 , pady=10)

        storages = self.table.insert_into_combobox()
        status_options = [s[0] for s in storages]
        status_options.append("الكل")

        self.search_combobox_ = CTkComboBox(self.frame_for_button_label, values=status_options, height=35, state="readonly", command=self.search_combobox)
        self.search_combobox_.set("بحث")
        self.search_combobox_.grid(row=1,column=5 ,padx=20 , pady=10)
        #search entry
        self.search_entry = CTkEntry(self.frame_for_button_label,placeholder_text="...البحث",corner_radius=21,font=("Arial", 13),height=30)
        self.search_entry.bind("<KeyRelease>",self.search_prodect)
        self.search_entry.grid(row=1,column=0 ,padx=20 , pady=10,sticky='ew')


    def labels(self):
        #عنوان
        CTkLabel(self.frame_for_button_label ,text="المخزن",font=("Arial",20),text_color="white",height=40,corner_radius=21).grid(row=0,column=0 ,columnspan=3,padx=20 , pady=5 ,sticky='w')
        #labels table
        CTkLabel(self.scrollbar_frame ,text="اسم مخزن",font=("Arial",15)).grid(row=0,column=0)
        CTkLabel(self.scrollbar_frame ,text="اسم منتج",font=("Arial",15)).grid(row=0,column=1)
        CTkLabel(self.scrollbar_frame ,text="الكميه متوفره",font=("Arial",15)).grid(row=0,column=2)
        CTkLabel(self.scrollbar_frame ,text="سعر المنتج",font=("Arial",15)).grid(row=0,column=3)
        CTkLabel(self.scrollbar_frame ,text="سعر شراء",font=("Arial",15)).grid(row=0,column=4)
        CTkLabel(self.scrollbar_frame ,text="حالة منتج",font=("Arial",15)).grid(row=0,column=5)
        CTkLabel(self.scrollbar_frame ,text="نوع منتج",font=("Arial",15)).grid(row=0,column=6)
        CTkLabel(self.scrollbar_frame ,text="الحد الادنى",font=("Arial",15)).grid(row=0,column=7)
        CTkLabel(self.scrollbar_frame ,text="المورد",font=("Arial",15)).grid(row=0,column=8)
        CTkLabel(self.scrollbar_frame ,text="تاريخ طلب",font=("Arial",15)).grid(row=0,column=9)
        ttk.Separator(self.scrollbar_frame, orient='horizontal').grid(row=1,column=0 ,columnspan=16 ,sticky='ew',pady=10)
    
    def show_prodect(self):
        
        for i ,data in enumerate(self.database.raied_all_data() ,start=1):
            row_ = i+2
            CTkLabel(self.scrollbar_frame ,text=data[19],font=("Arial",13)).grid(row=row_,column=0,pady=10)
            CTkLabel(self.scrollbar_frame ,text=data[1],font=("Arial",13)).grid(row=row_,column=1,pady=10)
            CTkLabel(self.scrollbar_frame ,text=data[11],font=("Arial",13)).grid(row=row_,column=2,pady=10)
            CTkLabel(self.scrollbar_frame ,text=data[3],font=("Arial",13)).grid(row=row_,column=3,pady=10)
            CTkLabel(self.scrollbar_frame ,text=data[13],font=("Arial",13)).grid(row=row_,column=4,pady=10)
            CTkLabel(self.scrollbar_frame ,text=data[4],font=("Arial",13)).grid(row=row_,column=5,pady=10)
            CTkLabel(self.scrollbar_frame ,text=data[5],font=("Arial",13)).grid(row=row_,column=6,pady=10)
            CTkLabel(self.scrollbar_frame ,text=data[6],font=("Arial",13)).grid(row=row_,column=7,pady=10)
            CTkLabel(self.scrollbar_frame ,text=data[7],font=("Arial",13)).grid(row=row_,column=8,pady=10)
            CTkLabel(self.scrollbar_frame ,text=data[10],font=("Arial",13)).grid(row=row_,column=9,pady=10)
            
            #btn
            self.edit_btn = CTkButton(self.scrollbar_frame,text="تعديل",fg_color="#FF9800",hover_color="#F57C00",text_color="black",width=40,command=lambda pdata=data[0]: self.edit_product(product_data=pdata))
            self.edit_btn.grid(row=row_,column=10 ,pady=10,padx=10)

            self.show_btn = CTkButton(self.scrollbar_frame,text="عرض",text_color="black",width=40)
            self.show_btn.grid(row=row_,column=11,pady=10,padx=10)

            self.delete_btn = CTkButton(self.scrollbar_frame,text="حذف",fg_color="#ff0000",hover_color="#cc0000",text_color="black" ,width=40,command=lambda pid=(data[0]): self.delete_product(pid))
            self.delete_btn.grid(row=row_,column=12,pady=10,padx=10)
    def search_prodect(self,event=None):
        input = self.search_entry.get().lower()
        output=self.database.search_products(search_term=input)
        for widget in self.scrollbar_frame.winfo_children():
            widget.destroy()
        self.labels()
        for i ,data in enumerate(output ,start=1):
            row_ = i+2
            CTkLabel(self.scrollbar_frame ,text=data[19],font=("Arial",13)).grid(row=row_,column=0,pady=10)
            CTkLabel(self.scrollbar_frame ,text=data[1],font=("Arial",13)).grid(row=row_,column=1,pady=10)
            CTkLabel(self.scrollbar_frame ,text=data[11],font=("Arial",13)).grid(row=row_,column=2,pady=10)
            CTkLabel(self.scrollbar_frame ,text=data[3],font=("Arial",13)).grid(row=row_,column=3,pady=10)
            CTkLabel(self.scrollbar_frame ,text=data[13],font=("Arial",13)).grid(row=row_,column=4,pady=10)
            CTkLabel(self.scrollbar_frame ,text=data[4],font=("Arial",13)).grid(row=row_,column=5,pady=10)
            CTkLabel(self.scrollbar_frame ,text=data[5],font=("Arial",13)).grid(row=row_,column=6,pady=10)
            CTkLabel(self.scrollbar_frame ,text=data[6],font=("Arial",13)).grid(row=row_,column=7,pady=10)
            CTkLabel(self.scrollbar_frame ,text=data[7],font=("Arial",13)).grid(row=row_,column=8,pady=10)
            CTkLabel(self.scrollbar_frame ,text=data[10],font=("Arial",13)).grid(row=row_,column=9,pady=10)
            
            
            #btn
            self.edit_btn = CTkButton(self.scrollbar_frame,text="تعديل",fg_color="#FF9800",hover_color="#F57C00",text_color="black",width=40,command=lambda pdata=data[0]: self.edit_product(product_data=pdata))
            self.edit_btn.grid(row=row_,column=10 ,pady=10,padx=10)

            self.show_btn = CTkButton(self.scrollbar_frame,text="عرض",text_color="black",width=40)
            self.show_btn.grid(row=row_,column=11,pady=10,padx=10)

            self.delete_btn = CTkButton(self.scrollbar_frame,text="حذف",fg_color="#ff0000",hover_color="#cc0000",text_color="black" ,width=40,command=lambda pid=(data[0]): self.delete_product(pid))
            self.delete_btn.grid(row=row_,column=12,pady=10,padx=10)
    def search_combobox(self,selected):
        if selected =="الكل":
            outputcombo = self.database.raied_all_data()
            
        else:
            outputcombo = self.database.search_storage_only(selected=selected)

    # تفريغ المحتوى القديم
        for widget in self.scrollbar_frame.winfo_children():
            widget.destroy()

        self.labels()
        for i ,data in enumerate(outputcombo ,start=1):
            row_ = i+2
            CTkLabel(self.scrollbar_frame ,text=data[19],font=("Arial",13)).grid(row=row_,column=0,pady=10)
            CTkLabel(self.scrollbar_frame ,text=data[1],font=("Arial",13)).grid(row=row_,column=1,pady=10)
            CTkLabel(self.scrollbar_frame ,text=data[11],font=("Arial",13)).grid(row=row_,column=2,pady=10)
            CTkLabel(self.scrollbar_frame ,text=data[3],font=("Arial",13)).grid(row=row_,column=3,pady=10)
            CTkLabel(self.scrollbar_frame ,text=data[13],font=("Arial",13)).grid(row=row_,column=4,pady=10)
            CTkLabel(self.scrollbar_frame ,text=data[4],font=("Arial",13)).grid(row=row_,column=5,pady=10)
            CTkLabel(self.scrollbar_frame ,text=data[5],font=("Arial",13)).grid(row=row_,column=6,pady=10)
            CTkLabel(self.scrollbar_frame ,text=data[6],font=("Arial",13)).grid(row=row_,column=7,pady=10)
            CTkLabel(self.scrollbar_frame ,text=data[7],font=("Arial",13)).grid(row=row_,column=8,pady=10)
            CTkLabel(self.scrollbar_frame ,text=data[10],font=("Arial",13)).grid(row=row_,column=9,pady=10)
            
            
            #btn
            self.edit_btn = CTkButton(self.scrollbar_frame,text="تعديل",fg_color="#FF9800",hover_color="#F57C00",text_color="black",width=40,command=lambda pdata=data[0]: self.edit_product(product_data=pdata))
            self.edit_btn.grid(row=row_,column=10 ,pady=10,padx=10)

            self.show_btn = CTkButton(self.scrollbar_frame,text="عرض",text_color="black",width=40)
            self.show_btn.grid(row=row_,column=11,pady=10,padx=10)

            self.delete_btn = CTkButton(self.scrollbar_frame,text="حذف",fg_color="#ff0000",hover_color="#cc0000",text_color="black" ,width=40,command=lambda pid=(data[0]): self.delete_product(pid))
            self.delete_btn.grid(row=row_,column=12,pady=10,padx=10)

    def frame_grid_row_(self):
        #هاذا لل سكرول فريم
        
        #لل فريم اساسي
        self.main_storge_frame.grid_columnconfigure(0,weight=1)
        self.main_storge_frame.grid_columnconfigure(1,weight=1)
        #فريم ازرار و بحث الى اخره
        self.frame_for_button_label.grid_columnconfigure(0,weight=1)
        self.frame_for_button_label.grid_columnconfigure(1,weight=1)

    def refresh_table(self):
        for child in self.scrollbar_frame.winfo_children():
            child.destroy()
        self.checkProduct.check_product()
        self.labels()
        self.show_prodect()
    def close_storge_frame(self):
        if self.main_storge_frame is not None :
            self.main_storge_frame.destroy()
            self.main_storge_frame = None
            self.scrollbar_frame = None

class open_close_storge:
    def __init__(self,root):
        self.root = root
        self.storge_view = storge_view(root) 
    def open_storge(self):
        try:
            if self.storge_view.main_storge_frame is None:
                self.storge_view.setup_storge_frame()
            else:
                self.storge_view.close_storge_frame()
        except Exception as e:
            print(e)
    def close_storge(self):
        try:
            if self.storge_view.main_storge_frame is not None:
                self.storge_view.close_storge_frame()
        except Exception as e:
            print(e)
        