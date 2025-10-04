
        self.check = cheek_product()

    def RunApp(self):
        self.app = Dashboard()
        self.check.checkSatuts()

if __name__ == "__main__":
    main_app = MainApp()
    main_app.RunApp()