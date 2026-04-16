from PyQt5.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel

from ui.product_window import ProductWindow
from ui.sales_window import SalesWindow


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gestion des ventes et des stocks")
        self.setGeometry(300, 150, 450, 250)

        self.product_window = None
        self.sales_window = None

        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()

        title = QLabel("Application de gestion des ventes et des stocks")
        title.setStyleSheet("font-size: 16px; font-weight: bold; margin-bottom: 15px;")
        layout.addWidget(title)

        btn_products = QPushButton("Gestion des produits")
        btn_products.clicked.connect(self.open_products)
        layout.addWidget(btn_products)

        btn_sales = QPushButton("Gestion des ventes")
        btn_sales.clicked.connect(self.open_sales)
        layout.addWidget(btn_sales)

        self.setLayout(layout)

    def open_products(self):
        self.product_window = ProductWindow()
        self.product_window.show()

    def open_sales(self):
        self.sales_window = SalesWindow()
        self.sales_window.show()