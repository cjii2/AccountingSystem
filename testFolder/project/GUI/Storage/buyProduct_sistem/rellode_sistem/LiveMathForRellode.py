from customtkinter import CTkFrame,CTkLabel,CTkButton
import tkinter as tk
from project.Database.storge_all_data.DataBaseOfStorge import materials_manage_add_tables
# from project.Database.mathing_all import 

class LiveMath:
    def __init__(self,show_frame,ent1,ent2,ID):
        self.ID_=ID
        self.show_frame=show_frame
        self.TheLiveMathing=CTkFrame(self.show_frame,width=200,height=20,corner_radius=20)
        self.TheLiveMathing.grid_columnconfigure((0,1), weight=0)
        self.TheLiveMathing.grid(row=0,column=4,padx=10,pady=10,sticky="e")
        # متغيرات نصية تبدأ بـ "0"
        

        # بيانات
        self.db = materials_manage_add_tables()
        # self.sellDB = mathing_all()
        self.data = self.db.get_product_by_id(product_id=self.ID_)
        # المتغيرين الذي سيحتويان على القيم المدخلة
        self.ent1_var = tk.StringVar(value=0)
        self.ent2_var = tk.StringVar(value=0)

        self.ent1 = ent1
        self.ent1.configure(textvariable=self.ent1_var)
        self.ent2 = ent2
        self.ent2.configure(textvariable=self.ent2_var)

        

        self.Pricelabel = CTkLabel(self.TheLiveMathing, text="")
        self.Pricelabel.grid(row=0,column=0,padx=5,pady=5, sticky='w')

        self.qtyLabel = CTkLabel(self.TheLiveMathing, text="")
        self.qtyLabel.grid(row=1,column=0,padx=5,pady=5, sticky='w')

        self.build_ui()

    def update_product_sale_quantity(self):
        # self.sellDB.nagtiveProductQuantity(ID=self.ID_, quantity=self.ent1.get())
        # print(self.ID_)
        pass
    def test(self):
        print(self.data[13])
    def build_ui(self):
        CTkLabel(self.TheLiveMathing, text=":سعر كميه", font=("Arial", 16)).grid(row=0,column=1,padx=10,pady=5, sticky='w')
        self.ent1.bind("<FocusIn>", self.on_focus_in1)
        self.ent1.bind("<FocusOut>", self.on_focus_out1)
        self.ent1.bind("<KeyRelease>", self.mathed)

        CTkLabel(self.TheLiveMathing, text=":كميه", font=("Arial", 16)).grid(row=1,column=1,padx=1,pady=5, sticky='w')
        self.ent2.bind("<FocusIn>", self.on_focus_in2)
        self.ent2.bind("<FocusOut>", self.on_focus_out2)
        self.ent2.bind("<KeyRelease>", self.mathed)

        # self.button = CTkButton(self.TheLiveMathing, text="test", command=self.test)
        # self.button.grid(row=2,column=0,padx=5,pady=5, sticky='ew')

        self.mathed()

    # سلوك الحقول عند الدخول/الخروج (تظهر 0 افتراضياً وتُمسح عند التركيز)
    def on_focus_in1(self, event):
        if self.ent1_var.get() == "0":
            self.ent1_var.set("")
    def on_focus_out1(self, event):
        if self.ent1_var.get().strip() == "":
            self.ent1_var.set("0")

    def on_focus_in2(self, event):
        if self.ent2_var.get() == "0":
            self.ent2_var.set("")
    def on_focus_out2(self, event):
        if self.ent2_var.get().strip() == "":
            self.ent2_var.set("0")

    # دالة الحساب — آمنة ضد نصوص غير رقمية
    def mathed(self, event=None):
        def to_number(s):
            s = s.strip()
            if s == "":
                return 0
            try:
                # لو فيه فاصلة عشرية نرجع float، وإلا int
                if "." in s:
                    return float(s)
                return int(s)
            except ValueError:
                return 0  # أي إدخال غير صحيح يعامل كصفر

        a = to_number(self.ent1_var.get())
        pe = to_number(self.ent2_var.get())
        b = to_number(str(self.data[11]))
        p = to_number(str(self.data[13]))
        result = a + b
        
        # quantity - a = بيانات محدثه في sell_product
        if pe:
            result_2= pe*a
        else:
            result_2=p*a

        # عرض بصيغة مناسبة (بدون .0 إذا كان عدد صحيح)
        if isinstance(result, float) and result.is_integer():
            display = str(int(result))
        else:
            display = str(result)

        if isinstance(result_2, float) and result_2.is_integer():
            display2 = str(int(result_2))
        else:
            display2 = str(result_2)
        
        self.qtyLabel.configure(text=display)
        self.Pricelabel.configure(text=display2)
        