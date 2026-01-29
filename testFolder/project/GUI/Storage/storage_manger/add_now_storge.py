from customtkinter import CTkLabel,CTkScrollableFrame,CTkButton,CTkEntry,CTkToplevel
from project.Database.storge_all_data.DataBaseOfStorge import storge_table
class AddNowStorge:
    def __init__(self,main_storge_frame):
        self.Main = main_storge_frame
        self.db = storge_table()

    def setup_addnowstorge(self):
        self.add_storge_toplevel = CTkToplevel(self.Main)
        self.add_storge_toplevel.grid_columnconfigure((0,1),weight=1)
        self.add_storge_toplevel.title("اضافة مخزن جديد")

        self.add_storge_toplevel.lift()
        self.add_storge_toplevel.focus_force()
        self.add_storge_toplevel.grab_set()
        self.center_window()
        self.labels_entries()
        self.buttons()

    def buttons(self):
        CTkButton(self.add_storge_toplevel,text="حفظ",
                  fg_color="#32CD32",
                  hover_color="dark green",
                  font=("Arial",14),
                  text_color="black",
                  command=self.add_the_data).grid(row=5,columnspan=2,sticky="ew",padx=10,pady=10)

    def add_the_data(self):
        """إضافة البيانات إلى قاعدة البيانات وإغلاق النافذة"""
        self.db.add_the_storge(
                storge_name=self.name_storage.get(),
                storge_location=self.location_storage.get(),
                boss=self.manager_storage.get(),
                note=self.note_storage.get()
            )
         
    def labels_entries(self):
        CTkLabel(self.add_storge_toplevel,height=60,text="اسم المخزن",font=("Arial",15)).grid(row=0,column=0,sticky="w",padx=10)
        self.name_storage = CTkEntry(self.add_storge_toplevel, border_width=1,corner_radius=10,font=("Arial",13))
        self.name_storage.grid(row=1,column=0,sticky="ew",padx=10)

        CTkLabel(self.add_storge_toplevel,height=60,text="موقع مخزن",font=("Arial",15)).grid(row=0,column=1,sticky="w",padx=10)
        self.location_storage = CTkEntry(self.add_storge_toplevel, border_width=1,corner_radius=10,font=("Arial",13))
        self.location_storage.grid(row=1,column=1,sticky="ew",padx=10)

        CTkLabel(self.add_storge_toplevel,height=60,text="المدير",font=("Arial",15)).grid(row=2,column=0,sticky="w",padx=10)
        self.manager_storage = CTkEntry(self.add_storge_toplevel, border_width=1,corner_radius=10,font=("Arial",13))
        self.manager_storage.grid(row=3,column=0,sticky="ew",padx=10)

        CTkLabel(self.add_storge_toplevel,height=60,text="ملاحظات",font=("Arial",15)).grid(row=2,column=1,sticky="w",padx=10)
        self.note_storage = CTkEntry(self.add_storge_toplevel, border_width=1,corner_radius=10,font=("Arial",13))
        self.note_storage.grid(row=3,column=1,sticky="ew",padx=10)
    

    def center_window(self):
        """وضع نافذة الإضافة في المنتصف"""
        self.add_storge_toplevel.update_idletasks()
        width, height = 500, 700
        screen_width = self.add_storge_toplevel.winfo_screenwidth()
        screen_height = self.add_storge_toplevel.winfo_screenheight()
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2
        self.add_storge_toplevel.geometry(f"{width}x{height}+{x}+{y}")
        