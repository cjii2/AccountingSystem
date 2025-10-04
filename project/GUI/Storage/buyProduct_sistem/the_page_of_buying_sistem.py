from customtkinter import CTkFrame ,CTkLabel,CTkButton,CTkScrollableFrame
from .pages_buying_sistem import pages
class buying_frame:
    def __init__(self, root):
        self.root = root
        self.buying_frame = None
        self.page = None   # نخليه فاضي لين ما نجهز الفريم


    def show_frame(self):
        self.buying_frame = CTkFrame(self.root)
        self.buying_frame.pack(fill='both', expand=True)

        self.frame()
        self.label()
        self.buttons()

        # هنا بعد ما صار عندنا buying_frame حقيقي
        self.page = pages(self.buying_frame)

    def frame(self):
        self.buttons_frame = CTkFrame(self.buying_frame, width=100)
        self.buttons_frame.pack(side="left", fill="y")
        
    def buttons(self):
        self.rellode_stock = CTkButton(
            self.buttons_frame, 
            text="اعادة تعبيئة المخزن", 
            font=("Arial", 15),
            fg_color="transparent",
            hover_color="#6D6D6D",
            command=self.show_rellode
        )
        self.rellode_stock.grid(row=1, column=0, padx=10, pady=10)

        self.buy_new_product = CTkButton(
            self.buttons_frame, 
            text="شراء منتج جديد",fg_color="transparent",hover_color="#6D6D6D",
            font=("Arial", 15),
            command=self.show_buy_product
        )
        self.buy_new_product.grid(row=2, column=0, padx=10, pady=10)

    def label(self):
        CTkLabel(
            self.buttons_frame, 
            text="خيارات شراء", 
            font=("Arial", 20, "bold")
        ).grid(row=0, column=0, padx=10, pady=10)

    def close(self):
        if self.buying_frame is not None:
            self.buying_frame.destroy()
            self.buying_frame = None
            self.page = None  # نفرغها كمان

    def show_rellode(self):
        if self.page:
            self.page.show_rellode_page()
    def show_buy_product(self):
        if self.page:
            self.page.buy_product_page()


class setup_buying_frame:
    def __init__(self, root):
        self.root = root
        self.frame = buying_frame(self.root)
        
    def setup_frame(self):
        try:
            if self.frame.buying_frame is None:
                self.frame.show_frame()
            else:
                self.frame.close()
        except Exception as a:
            print(f"this error in the_page_of_buying_sistem into class setup_buying_frame: {a}")

    def close(self):
        if self.frame.buying_frame is not None:
            self.frame.close()
