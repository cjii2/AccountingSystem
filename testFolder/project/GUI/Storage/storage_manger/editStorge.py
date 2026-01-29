from customtkinter import CTkEntry,CTkLabel,CTkToplevel,CTkButton
from project.Database.storge_all_data.DataBaseOfStorge import storge_table
class EditStorage:
    def __init__(self,main_storge_frame):
        self.frame = main_storge_frame
        
        self.db = storge_table()


    def setupEditStorageWindow(self):
        self.EditStorageToplevel = CTkToplevel(self.frame)
        self.EditStorageToplevel.grid_columnconfigure((0,1),weight=1)
        self.EditStorageToplevel.title("تعديل مخزن")

        self.EditStorageToplevel.lift()
        self.EditStorageToplevel.focus_force()
        self.EditStorageToplevel.grab_set()
        self.center_window()
        self.labels_entries()
        self.buttons()

    def buttons(self):
        CTkButton(self.EditStorageToplevel,text="حفظ",
                  fg_color="#32CD32",
                  hover_color="dark green",
                  font=("Arial",14),
                  text_color="black",
                  command=lambda:self.SaveData()).grid(row=5,columnspan=2,sticky="ew",padx=10,pady=10)

         
    def labels_entries(self):
        CTkLabel(self.EditStorageToplevel,height=60,text="اسم المخزن",font=("Arial",15)).grid(row=0,column=0,sticky="w",padx=10)
        self.name_storage = CTkEntry(self.EditStorageToplevel, border_width=1,corner_radius=10,font=("Arial",13))
        self.name_storage.grid(row=1,column=0,sticky="ew",padx=10)

        CTkLabel(self.EditStorageToplevel,height=60,text="موقع مخزن",font=("Arial",15)).grid(row=0,column=1,sticky="w",padx=10)
        self.location_storage = CTkEntry(self.EditStorageToplevel, border_width=1,corner_radius=10,font=("Arial",13))
        self.location_storage.grid(row=1,column=1,sticky="ew",padx=10)

        CTkLabel(self.EditStorageToplevel,height=60,text="المدير",font=("Arial",15)).grid(row=2,column=0,sticky="w",padx=10)
        self.manager_storage = CTkEntry(self.EditStorageToplevel, border_width=1,corner_radius=10,font=("Arial",13))
        self.manager_storage.grid(row=3,column=0,sticky="ew",padx=10)

        CTkLabel(self.EditStorageToplevel,height=60,text="ملاحظات",font=("Arial",15)).grid(row=2,column=1,sticky="w",padx=10)
        self.note_storage = CTkEntry(self.EditStorageToplevel, border_width=1,corner_radius=10,font=("Arial",13))
        self.note_storage.grid(row=3,column=1,sticky="ew",padx=10)
    
    def insertDataIntoEntry(self,ID):
        self.id = ID
        data = self.db.reaid_the_data_in_storge_With_ID(self.id)
        for i,Datas in enumerate(data):
            self.name_storage.insert("end",Datas[1])
            self.location_storage.insert("end",Datas[2])
            self.manager_storage.insert("end",Datas[3])
            self.note_storage.insert("end",Datas[4])
    def EditingData(self):
        
        self.db.editStorgeData(
                ID=self.id,
                NameEdit=self.name_storage.get(),
                LocationEdit=self.location_storage.get(),
                BossEdit=self.manager_storage.get(),
                NoteEdit=self.note_storage.get()
            )
    def SaveData(self):
        try:
            self.EditingData()
        except Exception as error:
            print(error)
    def center_window(self):
        """وضع نافذة الإضافة في المنتصف"""
        self.EditStorageToplevel.update_idletasks()
        width, height = 500, 700
        screen_width = self.EditStorageToplevel.winfo_screenwidth()
        screen_height = self.EditStorageToplevel.winfo_screenheight()
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2
        self.EditStorageToplevel.geometry(f"{width}x{height}+{x}+{y}")