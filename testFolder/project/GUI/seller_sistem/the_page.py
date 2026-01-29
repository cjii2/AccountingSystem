# import os
# import sys
# os.path.abspath(os.path.join(os.path.dirname(__file__), '..','..','..' ))

from customtkinter import CTkFrame, CTkButton,CTkOptionMenu,CTkScrollableFrame,CTkEntry
# from .SellNormalMode import view_product
from .MainConnect import MainConnect
# from ...Database.mathing_all import mathing_all
class seller_page:
    def __init__(self,root):
        self.root = root
        self.Main_page = None
        
    def setup_the_page(self):
            self.Main_page = CTkFrame(self.root,fg_color="#1E1E1E" )
            self.Main_page.pack(fill="both", expand=True)
        
            self.frames()
            # self.OptionButton()
            self.entries()
    def frames(self):
        self.final_frame = CTkFrame(master=self.Main_page, fg_color="#2C2C2C", height=100,corner_radius=0)
        self.final_frame.pack(side="bottom", fill="x")

        self.the_products_frame = CTkScrollableFrame(master=self.Main_page, fg_color="#2C2C2C", width=320)
        self.the_products_frame.pack(side="right",fill="y")
        
        
        self.the_list_frame = CTkScrollableFrame(master=self.Main_page, fg_color="#1E1E1E")
        self.the_list_frame.pack(side="top", fill="both",expand=True)


        self.products = MainConnect(the_products_frame=self.the_products_frame, the_list_frame=self.the_list_frame, final_frame=self.final_frame)
        

    def entries(self):
        self.search_entry = CTkEntry(self.final_frame,placeholder_text="ابحث عن منتج",width=200,height=30,font=("Arial", 16),fg_color="#2C2C2C",border_width=1,corner_radius=10)
        self.search_entry.pack(pady=10,padx=10,side="left",fill="x",expand=True)
    
        
    def grid_row_frames(self):
        self.Main_page.grid_columnconfigure(0, weight=1)
        self.Main_page.grid_columnconfigure(1, weight=1)

        for i in range(5):
            self.the_list_frame.grid_rowconfigure(i, weight=1)
        
        
        self.the_list_frame.grid_columnconfigure(0, weight=1)
    def close(self):
        if self.Main_page is not None:
            self.Main_page.destroy()
            self.Main_page = None
    

class close_open_seller:
    def __init__(self,root):
        self.root = root
        self.seller = seller_page(self.root)

    def show_seller_page(self):
        try:
            if self.seller.Main_page is None:
                self.seller.setup_the_page()
            else:
                self.seller.close()
        except Exception as e:
            print(f"this Error from the_page.py file: {e}")
    def hide_seller_page(self):
        try:

            if self.seller.Main_page is not None:
                self.seller.close()
        except Exception as e:
            print(f"this Error from the_page.py file: {e}")
            
        