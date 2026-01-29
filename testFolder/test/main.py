from customtkinter import *
from DATABASEONE import databaseone 
from DATABASETOW import Databasetow
# from connectAll import ConnectAll
class App:
    def __init__(self):
        self.root = CTk()
        self.root.geometry("500x800")
        self.users = databaseone()
        self.games = Databasetow()
        self.root.title('Test')

        self.ent1 = CTkEntry(self.root,width=100 ,placeholder_text="name")
        self.ent1.pack(pady=10)

        self.ent2 = CTkEntry(self.root, width=100,placeholder_text="password")
        self.ent2.pack(pady=10)

        self.ent3 = CTkEntry(self.root, width=100,placeholder_text="email")
        self.ent3.pack(pady=10)

        self.ent4 = CTkEntry(self.root, width=100,placeholder_text="win")
        self.ent4.pack(pady=10)

        self.ent5 = CTkEntry(self.root, width=100,placeholder_text="losse")
        self.ent5.pack(pady=10)

        self.btn = CTkButton(self.root,text='saveUsers',command=self.saveusers)
        self.btn.pack(pady=10)
        self.btn1 = CTkButton(self.root,text='savegame',command=self.savegame)
        self.btn1.pack(pady=10)

        self.show = CTkButton(self.root,text='show',command=self.users.read_all)
        self.show.pack(pady=10)

        # Removed test button as insert_game is not implemented
        
        self.scrolbar = CTkScrollableFrame(self.root)
        self.scrolbar.pack(fill="both",expand=True)
        self.lest()
    def lest(self):
        CTkLabel(self.scrolbar,text="Name",font=("Arial",17)).grid(row=0,column =0,padx=10 ,pady=10, sticky="ew")
        CTkLabel(self.scrolbar,text="Password",font=("Arial",17)).grid(row=0,column =1,padx=10 ,pady=10 , sticky="ew")
        CTkLabel(self.scrolbar,text="Email",font=("Arial",17)).grid(row=0,column =2,padx=10 ,pady=10 , sticky="ew")
        CTkLabel(self.scrolbar,text="Wins",font=("Arial",17)).grid(row=0,column =3,padx=10 ,pady=10 , sticky="ew")
        CTkLabel(self.scrolbar,text="Losses",font=("Arial",17)).grid(row=0,column =4,padx=10 ,pady=10 , sticky="ew")

        dataOne = self.users.show_users()
        dataTow = self.games.show_games()
        i = 1
        for row in dataOne:
            CTkLabel(self.scrolbar, text=row[2]).grid(row=i, column=0, padx=10, pady=10, sticky="ew")  # username
            CTkLabel(self.scrolbar, text=row[3]).grid(row=i, column=1, padx=10, pady=10, sticky="ew")  # password
            CTkLabel(self.scrolbar, text=row[4]).grid(row=i, column=2, padx=10, pady=10, sticky="ew")  # email
            if len(row) > 5:
                CTkLabel(self.scrolbar, text=row[5]).grid(row=i, column=3, padx=10, pady=10, sticky="ew")  # wins
            if len(row) > 6:
                CTkLabel(self.scrolbar, text=row[6]).grid(row=i, column=4, padx=10, pady=10, sticky="ew")  # losses

            show_btn = CTkButton(
                self.scrolbar,
                text="show",
                width=40,
                command=lambda pid=row[0]: self.show_user(pid)  # pass id only
            )
            show_btn.grid(row=i, column=5, padx=10, pady=10, sticky="ew")
            i += 1

        for row in dataTow:
            CTkLabel(self.scrolbar, text="Game").grid(row=i, column=0, padx=10, pady=10, sticky="ew")
            CTkLabel(self.scrolbar, text=row[1]).grid(row=i, column=1, padx=10, pady=10, sticky="ew")  # wins
            CTkLabel(self.scrolbar, text=row[2]).grid(row=i, column=2, padx=10, pady=10, sticky="ew")  # losses

            show_btn = CTkButton(
                self.scrolbar,
                text="show",
                width=40,
                command=lambda pid=row[0]: self.show_game(pid)  # pass id only
            )
            show_btn.grid(row=i, column=5, padx=10, pady=10, sticky="ew")
            i += 1
            
            # add = CTkButton(
            #     self.scrolbar,
            #     text="add",
            #     width=40,
            #     command=lambda pid=row[0]:self.addData.add_data_into_frame(frame2=self.frame2,ID=pid ,i=i))

            # add.grid(row=i, column=4, padx=10, pady=10, sticky="ew")

    def show_user(self, user_id):
        print(f"Showing user with ID: {user_id}")
        # You can add code to display user details here

    def show_game(self, game_id):
        print(f"Showing game with ID: {game_id}")
        # You can add code to display game details here

    def saveusers(self):

        self.users.insert_user(username=self.ent1.get(),
                                password=self.ent2.get(),
                                email=self.ent3.get())

    def savegame(self):
        self.games.insert_game(wins=self.ent4.get(),
                            losses=self.ent5.get())

if __name__ == '__main__':
    app = App()
    app.root.mainloop()