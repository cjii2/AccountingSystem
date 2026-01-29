# هاذا مكان عشان لما اختار منتج هو يروح على ستورج معين وصلت وصلت
from customtkinter import CTkLabel,CTkCheckBox,CTkScrollableFrame,CTkToplevel,CTkFrame,CTkButton,IntVar
from project.Database.storge_all_data.DataBaseOfStorge import materials_manage_add_tables
from tkinter import ttk,messagebox
class SelectProduct:
    def __init__(self,Main_storage_frame):
        self.home = Main_storage_frame
        self.materials = materials_manage_add_tables()
        self.vars = {}
    def setupUi(self,ID):
        self.ID_ = ID
        
            
        self.window = CTkToplevel(self.home)
        self.window.title("اختر المنتج")
         
        self.frame =CTkFrame(self.window,height=70)
        self.frame.pack(fill='x')

        self.scrolFrame=CTkScrollableFrame(self.window)
        self.scrolFrame.grid_columnconfigure((0,1,2,3,4,5,6,7,8,9),weight=1)
        self.scrolFrame.pack(fill="both",expand=True)
        self.center_window()
        self.SelectProductFromDatabase(self.scrolFrame)
        self.Discprision(self.frame)
        self.window.update_idletasks()  # تحديث واجهة المستخدم
        self.window.deiconify()         # لو كانت مصغرة
        self.window.lift()               # ترفع النافذة للأمام
        self.window.focus_force()        # تعطيها الفوكس
        self.window.grab_set() 

    def label(self,frame):

        CTkLabel(frame ,text="اسم منتج",font=("Arial",15)).grid(row=0,column=1)
        CTkLabel(frame ,text="الكميه متوفره",font=("Arial",15)).grid(row=0,column=2)
        CTkLabel(frame ,text="سعر المنتج",font=("Arial",15)).grid(row=0,column=3)
        CTkLabel(frame ,text="سعر شراء",font=("Arial",15)).grid(row=0,column=4)
        CTkLabel(frame ,text="حالة منتج",font=("Arial",15)).grid(row=0,column=5)
        CTkLabel(frame ,text="نوع منتج",font=("Arial",15)).grid(row=0,column=6)
        CTkLabel(frame ,text="الحد الادنى",font=("Arial",15)).grid(row=0,column=7)
        CTkLabel(frame ,text="المورد",font=("Arial",15)).grid(row=0,column=8)
        CTkLabel(frame ,text="تاريخ طلب",font=("Arial",15)).grid(row=0,column=9)
        ttk.Separator(frame).grid(row=1,columnspan=10,sticky='ew')
    def UpdateStorge(self):
        storage_id = self.ID_
        if messagebox.askyesno(title="تحديث المخازن",message=f"هل تريد تحديث المخازن؟")==True:
            for pid, var in self.vars.items():
                if var.get() == 1:  # إذا متعلم عليه
                    self.materials.c.execute("""
                        UPDATE Product_Table_Fields
                        SET storge_ID_ = ?
                        WHERE Product_ID = ?
                    """, (storage_id, pid))
                    self.materials.db.commit()
            self.updateWidget()
            messagebox.showinfo(title="تحديث المخازن", message="تم التحديث بنجاح")
    def SelectProductFromDatabase(self,frame):
        
        data =self.materials.raied_Unhaveing_storge_data()
        self.label(frame=frame)
        for i ,datas in enumerate(data,start=0):
            row_ = i+2
            var = IntVar(value=0)
            self.vars[datas[0]] = var
            CTkCheckBox(frame,text="اختار",variable=var).grid(row=row_,column=0,padx=(10,0),pady=(10,0))
            CTkLabel(frame ,text=datas[1],font=("Arial",13)).grid(row=row_,column=1,pady=10)
            CTkLabel(frame ,text=datas[11],font=("Arial",13)).grid(row=row_,column=2,pady=10)
            CTkLabel(frame ,text=datas[3],font=("Arial",13)).grid(row=row_,column=3,pady=10)
            CTkLabel(frame ,text=datas[13],font=("Arial",13)).grid(row=row_,column=4,pady=10)
            CTkLabel(frame ,text=datas[4],font=("Arial",13)).grid(row=row_,column=5,pady=10)
            CTkLabel(frame ,text=datas[5],font=("Arial",13)).grid(row=row_,column=6,pady=10)
            CTkLabel(frame ,text=datas[6],font=("Arial",13)).grid(row=row_,column=7,pady=10)
            CTkLabel(frame ,text=datas[7],font=("Arial",13)).grid(row=row_,column=8,pady=10)
            CTkLabel(frame ,text=datas[10],font=("Arial",13)).grid(row=row_,column=9,pady=10)
    def Discprision(self,frame):
        CTkButton(frame,text="حفظ",fg_color="#32CD32",hover_color="dark green",text_color="black",corner_radius=10,command=self.UpdateStorge).grid(row=0,column=0,padx=10,pady=20,sticky="e")

    def updateWidget(self):
        for children in self.scrolFrame.winfo_children():
            children.destroy()
        self.SelectProductFromDatabase(self.scrolFrame)
    def center_window(self):
        """وضع نافذة الإضافة في المنتصف"""
        self.window.update_idletasks()
        width, height = 900, 700
        screen_width = self.window.winfo_screenwidth()
        screen_height = self.window.winfo_screenheight()
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2
        self.window.geometry(f"{width}x{height}+{x}+{y}")
        