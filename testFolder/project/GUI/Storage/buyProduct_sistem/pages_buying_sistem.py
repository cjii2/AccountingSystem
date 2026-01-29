from .rellode_sistem.rellode_product import SetupRellodeFrame as setup_rellode_frame
from .buyProduct_sistem_2.the_buying_frame import SetupBuyingFrame

class pages:
    def __init__(self,buying_frame):
        self.rellode_frame = setup_rellode_frame(buying_frame)
        self.buy_frame = SetupBuyingFrame(buying_frame)

    def show_rellode_page(self):
        self.buy_frame.close_buying()
        self.rellode_frame.setup_rellode()

    def buy_product_page(self):
        self.rellode_frame.close_rellode()
        self.buy_frame.setup_buying()
        