# هنا البيع ك منتج يعني بيع بدون دينt
from project.Database.storge_all_data.DataBaseOfStorge import materials_manage_add_tables
from tkinter import ttk,messagebox

from customtkinter import CTkFrame,CTkButton,CTkLabel,CTkEntry
from project.Database.storge_all_data.DataBaseOfStorge import payments
# from datetime import datetime
# from dateutil.relativedelta import relativedelta
from project.Database.storge_all_data.DataBaseOfStorge import MathProducts
from project.Database.storge_all_data.cheek_product import cheek_product
from project.Database.storge_all_data.DataBaseOfStorge import DebtBuyedManger
class view_product:
    def __init__(self,the_products_frame, the_list_frame, final_frame,ree):
        self.frame = the_products_frame
        self.list_frame = the_list_frame
        self.final_frame=final_frame
        self.ree = ree
        self.checker = cheek_product()
        self.db = materials_manage_add_tables()
        self.debtData = DebtBuyedManger()
        self.pydb = payments()
        self.math = MathProducts()

        # self.now = datetime.now()
        
    
        self.buttons()
        self.show_labels()

    def closeNormalBuy(self):
        self.btn.destroy()
    

    # def refresh(self):
    #     self.save_data()
    #     self.checker.check_product()
    #     self.ree()

    def show_labels(self):
        normaldata = self.db.ReaidNormalProductToPending()
        debtDataForLoop = self.db.ReaidDebtProductToPending()
        CTkLabel(self.frame,text="اسم المنتج").grid(row=0,column=0,padx=5,pady=5)
        CTkLabel(self.frame,text="الكمية").grid(row=0,column=1,padx=5,pady=5)
        CTkLabel(self.frame,text="سعر").grid(row=0,column=2,padx=5,pady=5)
        CTkLabel(self.frame,text="الحالة").grid(row=0,column=3,padx=5,pady=5)
        CTkLabel(self.frame,text="نوع").grid(row=0,column=4,padx=5,pady=5)
        ttk.Separator(self.frame, orient='horizontal').grid(row=1 , column=0,columnspan=10, sticky="ew")
        for index, item in enumerate(normaldata,start=1):
            row = index + 1
            CTkLabel(self.frame,text=item[1]).grid(row=row,column=0,padx=5,pady=10)
            CTkLabel(self.frame,text=item[2]).grid(row=row,column=1,padx=5,pady=10)
            CTkLabel(self.frame,text=item[3]).grid(row=row,column=2,padx=5,pady=10)
            CTkLabel(self.frame,text=item[4]).grid(row=row,column=3,padx=5,pady=10)
            CTkLabel(self.frame,text=item[5]).grid(row=row,column=4,padx=5,pady=10)
            self.btn = CTkButton(self.frame,text="بيع",width=20,fg_color="#4CAF50",hover_color="dark green",text_color="black",
                                 command=lambda pid = item[0]:self.add_data_into_frame(the_list_frame=self.list_frame,ID=pid,i=index,choiceType="normal"))
            self.btn.grid(row=row,column=5,padx=5,pady=10)

            self.debtBtn=CTkButton(self.frame,text="دين",width=20,fg_color="#4CAF50",hover_color="dark green",text_color="black",
                                   command=lambda pid = item[0]:self.add_debt_into_frame(the_list_frame=self.list_frame,ID=pid,i=index))
            self.debtBtn.grid(row=row,column=6,padx=5,pady=10)
            
        for i,debtItem in enumerate(debtDataForLoop,start=1):
            row_ = index  + 1
            CTkLabel(self.frame,text=debtItem[1]).grid(row=row_,column=0,padx=5,pady=10)
            CTkLabel(self.frame,text=debtItem[2]).grid(row=row_,column=1,padx=5,pady=10)
            CTkLabel(self.frame,text=debtItem[3]).grid(row=row_,column=2,padx=5,pady=10)
            CTkLabel(self.frame,text=debtItem[4]).grid(row=row_,column=3,padx=5,pady=10)
            CTkLabel(self.frame,text=debtItem[5]).grid(row=row_,column=4,padx=5,pady=10)
            self.sellbtn = CTkButton(self.frame,text="بيع",width=20,fg_color="#4CAF50",hover_color="dark green",text_color="black",
                                     command=lambda pid = debtItem[0]:self.addDataProductDebtBuyed(the_list_frame=self.list_frame, ID=pid, i=index, choiceType="debt"))
            self.sellbtn.grid(row=row_,column=5,padx=5,pady=10)

            self.debtBtn2=CTkButton(self.frame,text="دين",width=20,fg_color="#4CAF50",hover_color="dark green",text_color="black",
                                    command=lambda pid = debtItem[0]:self.addDataProductDebtBuyed(the_list_frame=self.list_frame,ID=pid,i=i))
            self.debtBtn2.grid(row=row_,column=6,padx=5,pady=10)

#================================================================================================

#هاذا سكربت وما تحت مسوول كامل عن إضافة البيانات في صفحة البيع
        # قائمة الصفوف المعلّقة
        self.pending = []  # list of dicts: {id, entry, frame}
        self.debtPending=[]
    def test(self):
        print(f"Pending:\n {self.pending}")
        print(f"debtPending:\n {self.debtPending}")    
    def buttons(self):
        # self.print = CTkButton(self.final_frame, text="print",height=50 ,fg_color="#32CD32",text_color="black",font=("Arial", 16),border_width=0 ,hover_color="dark green",command=self.math.math_product_and_sales)
        # self.print.pack(pady=20, padx=10, side="right")

        self.add_the_buying_button = CTkButton(self.final_frame, text="إضافة عملية بيع",height=50 ,fg_color="#4CAF50",text_color="black",font=("Arial", 16),border_width=0 ,hover_color="dark green",command=lambda:self.SaveAllData())
        self.add_the_buying_button.pack(pady=20, padx=10, side="right")

        self.cansel_the_buying_button = CTkButton(self.final_frame, text="الغاء عمليه",height=50 ,fg_color="#FF4500",text_color="black",font=("Arial", 16),border_width=0 ,hover_color="dark red",command=lambda:self.cancelButton())
        self.cansel_the_buying_button.pack(pady=20, padx=10, side="right")

        CTkButton(self.final_frame, text="test",height=50 ,fg_color="#FF4500",text_color="black",font=("Arial", 16),border_width=0 ,hover_color="dark red",
                  command=lambda:self.test()).pack(pady=20, padx=10, side="right")
        

    def add_data_into_frame(self, the_list_frame, ID, i,choiceType):
        # تحديد الصف الجديد (بناءً على عدد الفريمات الموجودة)
        next_row = len([child for child in the_list_frame.winfo_children() if isinstance(child, CTkFrame)])

        data = self.db.ChoiceProductToPending(productID=ID,choiceType=choiceType)

        # تحقّق من وجود المنتج
        if not data:
            print(f"Product with ID {ID} not found.")
            return

        # فريم خاص بكل صف
        row_frame = CTkFrame(the_list_frame, corner_radius=10)
        row_frame.grid(row=next_row, column=0, columnspan=9, sticky="ew", pady=5, padx=5)
        # Configure columns individually (grid_columnconfigure doesn't accept tuples)
        for col in range(7):
            row_frame.grid_columnconfigure(col, weight=1)

        # البيانات الأساسية
        
        CTkLabel(row_frame, text=data[1], font=("Arial", 15)).grid(row=0, column=0, padx=50)
        CTkLabel(row_frame, text=data[2], font=("Arial", 15)).grid(row=0, column=1, padx=50)
        CTkLabel(row_frame, text=data[3], font=("Arial", 15)).grid(row=0, column=2, padx=50)
        CTkLabel(row_frame, text=data[4], font=("Arial", 15)).grid(row=0, column=3, padx=50)
        CTkLabel(row_frame, text=data[5], font=("Arial", 15)).grid(row=0, column=4, padx=50)
        CTkLabel(row_frame,text="").grid(sticky="ew",row=0,column=7,pady=10)

        # إدخال الكمية
        entry = CTkEntry(row_frame, width=70, height=25, font=("Arial", 13), placeholder_text="الكمية")
        entry.grid(row=0, column=5, padx=10)

        # زر الحذف
        CTkButton(
            row_frame,
            text="delete",
            width=50,
            fg_color="#FF4500",
            hover_color="dark red",
            text_color="black",
            command=lambda: self.delete_row(row_frame),
        ).grid(row=0, column=6, padx=10)

        # تخزين الصف في القائمة
        self.pending.append({
            "id": ID,
            "choiceType": choiceType,
            "entry": entry,
            "frame": row_frame,
        })
    def addDataProductDebtBuyed(self, the_list_frame, ID, i,choiceType):
        # تحديد الصف الجديد (بناءً على عدد الفريمات الموجودة)
        next_row = len([child for child in the_list_frame.winfo_children() if isinstance(child, CTkFrame)])

        data = self.db.ChoiceProductToPending(productID=ID,choiceType=choiceType)

        # تحقّق من وجود المنتج
        if not data:
            print(f"Product with ID {ID} not found.")
            return

        # فريم خاص بكل صف
        row_frame = CTkFrame(the_list_frame, corner_radius=10)
        row_frame.grid(row=next_row, column=0, columnspan=9, sticky="ew", pady=5, padx=5)
        # Configure columns individually (grid_columnconfigure doesn't accept tuples)
        for col in range(7):
            row_frame.grid_columnconfigure(col, weight=1)

        # البيانات الأساسية

        
        CTkLabel(row_frame, text=data[7], font=("Arial", 15)).grid(row=0, column=0, padx=50)
        CTkLabel(row_frame, text=data[8], font=("Arial", 15)).grid(row=0, column=1, padx=50)
        CTkLabel(row_frame, text=data[9], font=("Arial", 15)).grid(row=0, column=2, padx=50)
        CTkLabel(row_frame, text=data[10], font=("Arial", 15)).grid(row=0, column=3, padx=50)
        CTkLabel(row_frame, text=data[11], font=("Arial", 15)).grid(row=0, column=4, padx=50)
        CTkLabel(row_frame,text="").grid(sticky="ew",row=0,column=7,pady=10)
        # إدخال الكمية
        entry = CTkEntry(row_frame, width=70, height=25, font=("Arial", 13), placeholder_text="الكمية")
        entry.grid(row=0, column=5, padx=10)

        # زر الحذف
        CTkButton(
            row_frame,
            text="delete",
            width=50,
            fg_color="#FF4500",
            hover_color="dark red",
            text_color="black",
            command=lambda: self.delete_row(row_frame),
        ).grid(row=0, column=6, padx=10)

        # تخزين الصف في القائمة
        self.debtPending.append({
            "id": ID,
            "choiceType": choiceType,
            "entry": entry,
            "frame": row_frame,
        })
    def add_debt_into_frame(self, the_list_frame,ID, i):
        
        # تحديد الصف الجديد (بناءً على عدد الفريمات الموجودة)
        next_row = len([child for child in the_list_frame.winfo_children() if isinstance(child, CTkFrame)])

        data = self.db.ChoiceProductToPending(productID=ID)

        # تحقّق من وجود المنتج
        if not data:
            messagebox.showerror("خطأ",f"مافي بيانات {data} (:")
            return

        # فريم خاص بكل صف
        row_frame = CTkFrame(the_list_frame, corner_radius=10)
        row_frame.grid(row=next_row, column=0, columnspan=9, sticky="ew", pady=5, padx=5)
        # Configure columns individually (grid_columnconfigure doesn't accept tuples)
        for col in range(8):
            row_frame.grid_columnconfigure(col, weight=1)

        # البيانات الأساسية
        CTkLabel(row_frame, text=data[1], font=("Arial", 15)).grid(row=0, column=0, padx=50)
        CTkLabel(row_frame, text=data[11], font=("Arial", 15)).grid(row=0, column=1, padx=50)
        CTkLabel(row_frame, text=data[3], font=("Arial", 15)).grid(row=0, column=2, padx=50)
        CTkLabel(row_frame, text=data[4], font=("Arial", 15)).grid(row=0, column=3, padx=50)
        CTkLabel(row_frame, text=data[5], font=("Arial", 15)).grid(row=0, column=4, padx=50)
        CTkLabel(row_frame,text="").grid(sticky="ew",row=0,column=7,pady=10)

        # إدخال الكمية
        quantity = CTkEntry(row_frame, width=70, height=25, font=("Arial", 13), placeholder_text="الكمية")
        quantity.grid(row=0, column=5, padx=10)

        HowManyMonth = CTkEntry(row_frame, width=70, height=25, font=("Arial", 13), placeholder_text="خلال كم شهر")
        HowManyMonth.grid(row=0, column=6, padx=10)

        NameOfcustmer = CTkEntry(row_frame, width=70, height=25, font=("Arial", 13), placeholder_text="اسم مشتري")
        NameOfcustmer.grid(row=0, column=7, padx=10)
        # future_date = self.now + relativedelta(months=Debtentry)
        # زر الحذف
        CTkButton(
            row_frame,
            text="delete",
            width=50,
            fg_color="#FF4500",
            hover_color="dark red",
            text_color="black",
            command=lambda: self.delete_row(row_frame),
        ).grid(row=0, column=8, padx=10)

        # تخزين الصف في القائمة
        self.debtPending.append({
            "debtID": ID,
            "quantity": quantity,
            "HowManyMonth": HowManyMonth,
            "nameOfcustmer": NameOfcustmer,
            "frame": row_frame,
        })
    def delete_row(self, row_frame):
        """حذف صف واحد"""
        row_frame.destroy()
        self.pending = [p for p in self.pending if p["frame"] != row_frame]
        self.debtPending = [p for p in self.debtPending if p["frame"] != row_frame]
    def cancelButton(self):
        if messagebox.askyesno("تأكيد", "هل أنت متأكد من إلغاء جميع الصفوف؟"):
            self.cancel_all()
    def cancel_all(self):
        try:
            for item in list(self.pending):
                item["frame"].destroy()  # ← هذا يحذف الفريم كامل من الواجهة
            for item in list(self.debtPending):
                item["frame"].destroy()
            self.pending.clear()
            self.debtPending.clear()
        except Exception as e:
            print("Error in cancel_all:", e)
    def SaveAllData(self):
        if self.pending or self.debtPending:
            if messagebox.askyesno("تأكيد", "pending or debtpending"):
                self.save_data()
                self.SaveDebtsData()
                self.checker.check_product()
                self.ree()
        elif self.pending and not self.debtPending:
            if messagebox.askyesno("تأكيد", "pending"):
                self.save_data()
                self.checker.check_product()
                self.ree()
        elif self.debtPending and not self.pending:
            if messagebox.askyesno("تأكيد", "debtpending"):
                self.SaveDebtsData()
                self.checker.check_product()
                self.ree()
        else:
            messagebox.showwarning("تحذير", "لا يوجد بيانات للحفظ.")
        

    def save_data(self):
        """حفظ البيانات"""
        processed = []
        for item in list(self.pending):
            try:
                val_str = item["entry"].get().strip()
                if not val_str:
                    # لو الإدخال فاضي → إحذف الصف مباشرة
                    item["frame"].destroy()
                    processed.append(item)
                    continue

                # محاولة تحويل القيمة
                try:
                    yok = float(val_str)
                except ValueError:
                    # إدخال غير صالح → احذف الصف وأبلغ
                    messagebox.showerror("خطأ", f"ادخال غير صحيح لازم رقم: ({val_str})")
                    return

                # إضافة الدفع لقاعدة البيانات مع التاريخ/الوقت
                if item["choiceType"] == "normal":
                    self.math.MathSellerSistem(
                        ID=item["id"],
                        ProductQuantity=yok,
                        ProductTotalQuantity=yok)
                elif item["choiceType"] == "debt":
                    self.math.MathDebtBuyedProduct(
                        ID=item["id"],
                        ProductQuantity=yok,
                        ProductTotalQuantity=yok,)
                # حذف الصف بعد الحفظ
                item["frame"].destroy()
                processed.append(item)

            except Exception as e:
                # في حالة فشل غير متوقع، لا تترك الصف عالق
                print("Error in save_data:", e)
                item["frame"].destroy()
                processed.append(item)

        # إزالة الصفوف اللي انحفظت أو اتمسحت
        for item in processed:
            try:
                self.pending.remove(item)
            except ValueError:
                pass
    def SaveDebtsData(self):
        """حفظ البيانات"""
        processed = []
        for item in list(self.debtPending):
            try:
                val_str = item["quantity"].get().strip(),item["HowManyMonth"].get().strip(),item["nameOfcustmer"].get().strip()
                if not val_str:
                    # لو الإدخال فاضي → إحذف الصف مباشرة
                    item["frame"].destroy()
                    processed.append(item)
                    continue

                # محاولة تحويل القيمة
                try:
                    quantity = float(item["quantity"].get())
                    timeSet = int(item["HowManyMonth"].get())
                    NameOfcustmer = item["nameOfcustmer"].get()
                except ValueError:
                    # إدخال غير صالح → احذف الصف وأبلغ
                    messagebox.showerror("خطأ", "ادخال غير صحيح لازم رقم:")
                    return

                # إضافة الدفع لقاعدة البيانات مع التاريخ/الوقت
                if item["choiceType"] == "normal":
                    self.math.DeptMathSellerSystem(
                        ID=item["debtID"],
                        SaleQty=quantity,
                        HowManyMonth=timeSet,
                        NameOfDebtor=NameOfcustmer)
                # حذف الصف بعد الحفظ
                item["frame"].destroy()
                processed.append(item)

            except Exception as e:
                # في حالة فشل غير متوقع، لا تترك الصف عالق
                print("Error in save_data:", e)
                item["frame"].destroy()
                processed.append(item)

        # إزالة الصفوف اللي انحفظت أو اتمسحت
        for item in processed:
            try:
                self.debtPending.remove(item)
            except ValueError:
                pass