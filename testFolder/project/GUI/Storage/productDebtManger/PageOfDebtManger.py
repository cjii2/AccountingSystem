# هاذي صفحه حقت سداد ديون منتجات مشتراه
from customtkinter import CTkFrame,CTkScrollableFrame,CTkButton,CTkEntry,CTkLabel
# from .InsertTheDataIntoFrame import MaterialsManage
from project.Database.storge_all_data.DataBaseOfStorge import DebtBuyedManger
from tkinter import ttk
class PageOfDebtManger:
    def __init__(self,frame):
        self.frame=frame
        self.scrollableFrame=None
        self.InfoFrame= None
        # self.db = MaterialsManage()
        self.data = DebtBuyedManger()
    def showPage(self):
        # # self.db.ShowDebtProductThatsNotCompalted()
        # self.MainFrame=CTkFrame(self.frame)
        # self.MainFrame.pack(fill="both",expand=True)
        # self.MainFrame.grid_columnconfigure((0,1),weight=1)
        # self.MainFrame.grid_rowconfigure((1,1), weight=1)f

        self.scrollableFrame = CTkScrollableFrame(self.frame)
        self.scrollableFrame.grid(row=1,column=0,sticky="nsew",columnspan=2,rowspan=2)
        self.scrollableFrame.grid_columnconfigure((0,1,2,3,4,5,6,7,8,9),weight=1)

        self.labels()
        self.show_prodect()
    def InsertTheDataIntoLabelToPay(self,ID):
        try:
            if self.InfoFrame is None:
                self.InfoFrame=CTkFrame(self.MainFrame,height=100)
                self.InfoFrame.grid_columnconfigure((0,1,2,3,4,5,6,7,8),weight=1)
                self.InfoFrame.grid(row=0,column=0,columnspan=2,sticky="ew",pady=2)
                self.FaieldsToPay(ID=ID)
            else:
                self.InfoFrame.destroy()
                self.InfoFrame=None
        except Exception as error:
            print("this error in the frame into fille pageOfProductDebtManager : ",error)

    def test(self):
        self.db.ShowDebtProductThatsNotCompalted()
        self.upadateScroll()
    
    def labels(self):
        #عنوان
        # CTkLabel(self.frame_for_button_label ,text="المخزن",font=("Arial",20),text_color="white",height=40,corner_radius=21).grid(row=0,column=0 ,columnspan=3,padx=20 , pady=5 ,sticky='w')
        #labels table
        # CTkLabel(self.scrollableFrame ,text="اسم مخزن",font=("Arial",15)).grid(row=0,column=0)
        CTkLabel(self.scrollableFrame ,text="اسم منتج",font=("Arial",15)).grid(row=0,column=0)
        CTkLabel(self.scrollableFrame ,text="الكميه متوفره",font=("Arial",15)).grid(row=0,column=1)
        CTkLabel(self.scrollableFrame ,text="سعر المنتج",font=("Arial",15)).grid(row=0,column=2)
        CTkLabel(self.scrollableFrame ,text="سعر شراء",font=("Arial",15)).grid(row=0,column=3)
        CTkLabel(self.scrollableFrame ,text="حالة منتج",font=("Arial",15)).grid(row=0,column=4)
        CTkLabel(self.scrollableFrame ,text="نوع منتج",font=("Arial",15)).grid(row=0,column=5)
        CTkLabel(self.scrollableFrame ,text="الحد الادنى",font=("Arial",15)).grid(row=0,column=6)
        CTkLabel(self.scrollableFrame ,text="المورد",font=("Arial",15)).grid(row=0,column=7)
        CTkLabel(self.scrollableFrame ,text="كم دفعه باقي",font=("Arial",15)).grid(row=0,column=8)
        CTkLabel(self.scrollableFrame ,text="اخر مره تسدد فيها",font=("Arial",15)).grid(row=0,column=9)
        # CTkButton(self.scrollableFrame ,text="test",font=("Arial",15),command=self.test).grid(row=0,column=9)
        ttk.Separator(self.scrollableFrame, orient='horizontal').grid(row=1,column=0 ,columnspan=16 ,sticky='ew',pady=10)
    
    def show_prodect(self):
        self.labels()
        for i ,data in enumerate(self.data.GetDebtForm()):
            row_ = i+2
            CTkLabel(self.scrollableFrame ,text=data[2],font=("Arial",13)).grid(row=row_,column=0,pady=10)  #الاسم
            CTkLabel(self.scrollableFrame ,text=data[3],font=("Arial",13)).grid(row=row_,column=1,pady=10)  #الكمية
            CTkLabel(self.scrollableFrame ,text=data[4],font=("Arial",13)).grid(row=row_,column=2,pady=10)  #السعر
            CTkLabel(self.scrollableFrame ,text=data[10],font=("Arial",13)).grid(row=row_,column=3,pady=10) #سعر الشراء
            CTkLabel(self.scrollableFrame ,text=data[18],font=("Arial",13)).grid(row=row_,column=4,pady=10) #حالة منتج
            CTkLabel(self.scrollableFrame ,text=data[5],font=("Arial",13)).grid(row=row_,column=5,pady=10)  #نوع منتج
            CTkLabel(self.scrollableFrame ,text=data[6],font=("Arial",13)).grid(row=row_,column=6,pady=10)  #الاحد الادنى
            CTkLabel(self.scrollableFrame ,text=data[7],font=("Arial",13)).grid(row=row_,column=7,pady=10)  #المورد
            CTkLabel(self.scrollableFrame ,text=data[12],font=("Arial",13)).grid(row=row_,column=8,pady=10)
            CTkLabel(self.scrollableFrame ,text=data[10],font=("Arial",13)).grid(row=row_,column=9,pady=10)
            
            #btn
            self.edit_btn = CTkButton(self.scrollableFrame,text="سداد",fg_color="#FF9800",hover_color="#F57C00",text_color="black",width=40,command=lambda pdata=data[0]: self.InsertTheDataIntoLabelToPay(ID=pdata))
            self.edit_btn.grid(row=row_,column=10 ,pady=10,padx=10)

            # self.show_btn = CTkButton(self.scrollableFrame,text="سداد",text_color="black",width=40,command=self.test)
            # self.show_btn.grid(row=row_,column=11,pady=10,padx=10)

            self.delete_btn = CTkButton(self.scrollableFrame,text="حذف",fg_color="#ff0000",hover_color="#cc0000",text_color="black" ,width=40,command=lambda pid=(data[0]): self.delete_product(pid))
            self.delete_btn.grid(row=row_,column=11,pady=10,padx=10)
            
    def FaieldsToPay(self,ID):
        data = self.data.GetDebtByID(ID=ID)
        print(ID)
        # self.qtyProduct.delete(0,"end")
        # self.priceProduct.delete(0,"end")
        # self.buyedPriceProduct.delete(0,"end")
        # self.statusProduct.delete(0,"end")
        # self.typeProduct.delete(0,"end")
        # self.DebtTopay.delete(0,"end")

        CTkLabel(self.InfoFrame,text="الاسم",font=("Arial",13)).grid(row=0,column=0)
        self.nameProduct=CTkEntry(self.InfoFrame ,font=("Arial",13))
        self.nameProduct.delete(0)
        self.nameProduct.insert(0,data[2])
        self.nameProduct.grid(row=1,column=0,pady=10,padx=5)  #الاسم

        CTkLabel(self.InfoFrame,text="الكميه",font=("Arial",13)).grid(row=0,column=1)
        self.qtyProduct=CTkEntry(self.InfoFrame ,font=("Arial",13))
        self.qtyProduct.insert(0,data[3])
        self.qtyProduct.grid(row=1,column=1,pady=10,padx=5)  #الكمية

        CTkLabel(self.InfoFrame,text="السعر",font=("Arial",13)).grid(row=0,column=2)
        self.priceProduct=CTkEntry(self.InfoFrame ,font=("Arial",13))
        self.priceProduct.insert(0,data[4])
        self.priceProduct.grid(row=1,column=2,pady=10,padx=5)  #السعر

        CTkLabel(self.InfoFrame,text="سعر شراء",font=("Arial",13)).grid(row=0,column=3)
        self.buyedPriceProduct=CTkEntry(self.InfoFrame ,font=("Arial",13))
        self.buyedPriceProduct.insert(0,data[10])
        self.buyedPriceProduct.grid(row=1,column=3,pady=10,padx=5) #سعر الشراء

        CTkLabel(self.InfoFrame,text="حالة منتج",font=("Arial",13)).grid(row=0,column=4)
        self.statusProduct=CTkEntry(self.InfoFrame ,font=("Arial",13))
        self.statusProduct.insert(0,data[17])
        self.statusProduct.grid(row=1,column=4,pady=10,padx=5) #حالة منتج

        CTkLabel(self.InfoFrame,text="نوع منتج",font=("Arial",13)).grid(row=0,column=5)
        self.typeProduct=CTkEntry(self.InfoFrame ,font=("Arial",13))
        self.typeProduct.insert(0,data[5])
        self.typeProduct.grid(row=1,column=5,pady=10,padx=5)  #نوع منتج

        CTkLabel(self.InfoFrame,text="كم دفعه سدد",font=("Arial",13)).grid(row=0,column=6)
        self.DebtTopay=CTkEntry(self.InfoFrame ,font=("Arial",13))
        self.DebtTopay.insert(0,data[12])
        self.DebtTopay.grid(row=1,column=6,pady=10,padx=5)

    def hidePage(self):
        if self.scrollableFrame is not None:
            self.scrollableFrame.destroy()
            self.scrollableFrame=None
    def upadateScroll(self):
        for widegt in self.scrollableFrame.winfo_children():
            widegt.destroy()
        self.show_prodect()

class SetupProductDebtManager:
    def __init__(self,frame):
        self.debt = PageOfDebtManger(frame=frame)
        self.scrollframe = self.debt.scrollableFrame
    def setup(self):
        # self.debt.db.ShowDebtProductThatsNotCompalted()
        if self.debt.scrollableFrame is None:
            self.debt.showPage()
        else:
            self.debt.hidePage()
    def closedebtPage(self):
        self.debt.hidePage()
            