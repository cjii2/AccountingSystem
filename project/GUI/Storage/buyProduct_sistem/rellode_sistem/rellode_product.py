# هنا ملف اساسي لل واجهه و اخره

from customtkinter import (
    CTkFrame,
    CTkScrollableFrame,
    CTkLabel,
    CTkEntry,
    CTkButton,
)
# from ....Database.materials import materials_manage_add_tables
from .data_in_the_rellode import rellode_product_data_to_database
# from .LiveMathForRellode import LiveMath

class ShowRellodeFrame:
    def __init__(self, buying_frame):
        self.buying_frame = buying_frame
        self.show_frame = None
        self.quantity_entry = None
        self.price_entry = None
        self.scroll_frame = None
        # self.data_into_scrollbar = rellode_product_data_to_database(self.scroll_frame)
        # self.data_into_scrollbar.Database()
        # self.db = materials_manage_add_tables()

    def show_rellode(self):
        # الفريم الأساسي داخل buying_frame
        self.show_frame = CTkFrame(self.buying_frame)
        self.show_frame.pack(fill="both", expand=True)
        # ضبط الشبكة: صف العنوان ثم صف الإدخالات ثم صف الفريم القابل للسكرول
        self.show_frame.grid_rowconfigure(0, weight=0)  # العنوان
        self.show_frame.grid_rowconfigure(1, weight=0)  # الإدخالات والأزرار
        self.show_frame.grid_rowconfigure(2, weight=0)  # الفريم القابل للسكرول
        self.show_frame.grid_rowconfigure(3, weight=1) 
        self.show_frame.grid_columnconfigure(0, weight=1)
        self.show_frame.grid_columnconfigure(1, weight=1)
        self.show_frame.grid_columnconfigure(2, weight=1)
        self.show_frame.grid_columnconfigure(3, weight=1)
        self.show_frame.grid_columnconfigure(4, weight=1)

        # بناء العناصر
        self.label()
        self.entry()
        # self.button()
        self.frames()

        # self.LiveMath = LiveMath(show_frame=self.show_frame,
        #                          ent1=self.quantity_entry,
        #                          ent2=self.price_entry)

        

    def label(self):
        # عنوان أعلى النموذج
        label = CTkLabel(
            self.show_frame,
            text="إعادة تعبئة المخزن",
            font=("Arial", 20, "bold"),
        )
        label.grid(row=0, column=0, columnspan=2, padx=10, pady=10, sticky="w")

        

    def entry(self):
        
        CTkLabel(self.show_frame,text="المنتج",font=("Arial", 12, "bold")).grid(row=1, column=0, padx=5, sticky="w")
        self.name_entry = CTkEntry(
            self.show_frame,
            width=200,
            height=30,
            border_width=1,
            border_color="#969696",
            text_color="white"
        )
        self.name_entry.grid(row=2, column=0, padx=5, pady=5, sticky="ew")

        CTkLabel(self.show_frame,text="الكميه",font=("Arial", 12, "bold")).grid(row=1, column=1, padx=5, sticky="w")
        self.quantity_entry = CTkEntry(
            self.show_frame,
            width=200,
            height=30,
            border_width=1,
            border_color="#969696",
            text_color="white"
        )
        self.quantity_entry.grid(row=2, column=1, padx=5, pady=5, sticky="ew")
        
        CTkLabel(self.show_frame,text="السعر",font=("Arial", 12, "bold")).grid(row=1, column=2, padx=5, sticky="w")
        # حقل السعر
        self.price_entry = CTkEntry(
            self.show_frame,
            width=200,
            height=30,
            border_width=1,
            border_color="#969696",
            text_color="white"
        )
        self.price_entry.grid(row=2, column=2, padx=5, pady=5, sticky="ew")

        CTkLabel(self.show_frame,text="تاريخ قدوم منتج",font=("Arial", 12, "bold")).grid(row=1, column=3, padx=5, sticky="w")
        # هنا تاريخ قدوم
        self.datetime_entry = CTkEntry(
            self.show_frame,
            width=200,
            height=30,
            border_width=1,
            border_color="#969696",
            text_color="white"
        )
        self.datetime_entry.grid(row=2, column=3, padx=5, pady=0, sticky="ew")    

    def frames(self):
        # الفريم القابل للسكرول يتمدّد مع النافذة
        self.scroll_frame = CTkScrollableFrame(self.show_frame)
        self.scroll_frame.grid(
            row=3,
            column=0,
            columnspan=6,
            rowspan=6,
            sticky="nsew",
            padx=5,
            pady=(5, 10),
        )
        self.scroll_frame.grid_columnconfigure((0,1,2,3,4,5),weight=1)
        self.data_into_scrollbar = rellode_product_data_to_database(self.scroll_frame,
                                                                    self.quantity_entry,
                                                                    self.price_entry,
                                                                    self.datetime_entry,
                                                                    show_frame=self.show_frame,
                                                                    name_entry=self.name_entry,
                                                                    update_show_scroll_frame=self.update_show_scroll_frame)
        self.data_into_scrollbar.Database()
    def update_show_scroll_frame(self):
        for child in self.scroll_frame.winfo_children():
            child.destroy()
        self.data_into_scrollbar.Database()
    def hide_rellode(self):
        if self.show_frame is not None:
            self.show_frame.destroy()
            self.show_frame = None
            self.quantity_entry = None
            self.price_entry = None
            self.datetime_entry = None
            self.scroll_frame = None


class SetupRellodeFrame:
    def __init__(self, buying_frame):
        self.frame = ShowRellodeFrame(buying_frame)

    def setup_rellode(self):
        try:
            if self.frame.show_frame is None:
                self.frame.show_rellode()
            else:
                self.frame.hide_rellode()
        except Exception as e:
            print(f"this error in setup rellode frame : {e}")

    def close_rellode(self):
        self.frame.hide_rellode()