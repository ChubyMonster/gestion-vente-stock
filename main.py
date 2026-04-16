import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton, QMessageBox

from database import init_db
from ui.main_window import MainWindow
from excel_report import generer_rapport_excel


class AppLauncher(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Lancement de l'application")
        self.setGeometry(250, 120, 350, 200)
        self.main_window = None
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()

        btn_open = QPushButton("Ouvrir l'application")
        btn_open.clicked.connect(self.open_main_window)
        layout.addWidget(btn_open)

        btn_excel = QPushButton("Générer rapport Excel")
        btn_excel.clicked.connect(self.generate_excel)
        layout.addWidget(btn_excel)

        self.setLayout(layout)

    def open_main_window(self):
        self.main_window = MainWindow()
        self.main_window.show()

    def generate_excel(self):
        try:
            path = generer_rapport_excel()
            QMessageBox.information(self, "Succès", f"Rapport généré avec succès :\n{path}")
        except Exception as e:
            QMessageBox.critical(self, "Erreur", str(e))


if __name__ == "__main__":
    init_db()

    app = QApplication(sys.argv)
    window = AppLauncher()
    window.show()
    sys.exit(app.exec_())