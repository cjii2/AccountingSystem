from GUI.admin.dashboard import Dashboard
from project.Database.storge_all_data.cheek_product import cheek_product

class MainApp:
    def __init__(self):
        self.check = cheek_product()

    def RunApp(self):
        self.app = Dashboard()
        self.check.checkSatuts()

if __name__ == "__main__":
    main_app = MainApp()
    main_app.RunApp()