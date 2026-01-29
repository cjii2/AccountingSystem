from GUI.workers.workers_main import open_close_workermain
from GUI.Storage.product_into_storage.view_products import open_close_storge
from project.GUI.workers.Cheek_folder_worker.cheek_dashbord import MainApp
from project.GUI.seller_sistem.the_page import close_open_seller
from project.GUI.Storage.buyProduct_sistem.the_page_of_buying_sistem import setup_buying_frame
from project.GUI.Storage.storage_manger.view_storages import SetupStorage
from project.GUI.Storage.productDebtManger.PageOfDebtManger import SetupProductDebtManager
class pages:
    def __init__(self,root):
        self.root=root
        self.page_workerMain = open_close_workermain(self.root)
        self.storge = open_close_storge(self.root)
        self.cheek_worker_dashbord = MainApp(self.root)
        self.seller_page=close_open_seller(self.root)
        self.buying_product = setup_buying_frame(self.root)
        self.storage = SetupStorage(self.root)
        self.debtBuyedProducts = SetupProductDebtManager(self.root)
    def setup_worker_frame(self):
        self.storage.close_setup()
        self.buying_product.close()
        self.storge.close_storge()
        self.seller_page.hide_seller_page()
        self.cheek_worker_dashbord.close_frame()
        self.debtBuyedProducts.closedebtPage()
        self.page_workerMain.open_worker()

    def show_cheek_frame(self):
        self.debtBuyedProducts.closedebtPage()
        self.storage.close_setup()
        self.buying_product.close()
        self.page_workerMain.close_worker()
        self.storge.close_storge()
        self.seller_page.hide_seller_page()
        self.cheek_worker_dashbord.setup_the_frame()

    def show_storge_frame(self):
        self.debtBuyedProducts.closedebtPage()
        self.storage.close_setup()
        self.buying_product.close()
        self.page_workerMain.close_worker()
        self.cheek_worker_dashbord.close_frame()
        self.seller_page.hide_seller_page()
        self.storge.open_storge()

    def show_seller_page(self):
        self.debtBuyedProducts.closedebtPage()
        self.storage.close_setup()
        self.buying_product.close()
        self.page_workerMain.close_worker()
        self.cheek_worker_dashbord.close_frame()
        self.storge.close_storge()
        self.seller_page.show_seller_page()

    def show_buying_product_sistem(self):
        self.debtBuyedProducts.closedebtPage()
        self.storage.close_setup()
        self.page_workerMain.close_worker()
        self.cheek_worker_dashbord.close_frame()
        self.storge.close_storge()
        self.seller_page.hide_seller_page()
        self.buying_product.setup_frame()
    def setup_storage_frame_manger(self):
        self.debtBuyedProducts.closedebtPage()
        self.page_workerMain.close_worker()
        self.cheek_worker_dashbord.close_frame()
        self.storge.close_storge()
        self.seller_page.hide_seller_page()
        self.buying_product.close()
        self.storage.setup_frame()
    
    def Setup_debt_buyed_products(self):
        # متوقف هاذا موقتا هاذا مخزن ديون 
        self.storage.close_setup()
        self.page_workerMain.close_worker()
        self.cheek_worker_dashbord.close_frame()
        self.storge.close_storge()
        self.seller_page.hide_seller_page()
        self.buying_product.close()
        self.debtBuyedProducts.setup()