# هنا الربط بين الصفحات و اختيارات اذا دين او بيع
from .SellNormalMode import view_product
# from customtkinter import CTkOptionMenu

class MainConnect:
    def __init__(self,the_products_frame, the_list_frame, final_frame):
        self.TheProductFrame= the_products_frame
        self.TheListFrame=the_list_frame
        self.FinalFrame = final_frame
        self.products = view_product(the_products_frame=self.TheProductFrame, the_list_frame=self.TheListFrame, final_frame=self.FinalFrame,ree=self.Ree)
    def Ree(self):
        try:
            for widgt in self.TheProductFrame.winfo_children():
                widgt.destroy()
            self.products.show_labels()
        except Exception as e:
            print(f"this Error in the_page in funiton ree:{e}")