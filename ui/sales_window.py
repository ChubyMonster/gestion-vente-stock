from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QComboBox, QSpinBox, QMessageBox, QTableWidget, QTableWidgetItem
)

from models import get_all_produits, enregistrer_vente, get_all_ventes


class SalesWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gestion des ventes")
        self.setGeometry(380, 200, 900, 500)
        self.produits = []
        self.init_ui()
        self.load_produits()
        self.load_ventes()

    def init_ui(self):
        main_layout = QVBoxLayout()

        form_layout = QHBoxLayout()

        self.product_combo = QComboBox()

        self.quantity_input = QSpinBox()
        self.quantity_input.setMaximum(999999)

        btn_sell = QPushButton("Enregistrer la vente")
        btn_sell.clicked.connect(self.enregistrer_vente_action)

        btn_refresh = QPushButton("Actualiser")
        btn_refresh.clicked.connect(self.refresh_all)

        form_layout.addWidget(QLabel("Produit"))
        form_layout.addWidget(self.product_combo)
        form_layout.addWidget(QLabel("Quantité"))
        form_layout.addWidget(self.quantity_input)
        form_layout.addWidget(btn_sell)
        form_layout.addWidget(btn_refresh)

        main_layout.addLayout(form_layout)

        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels([
            "ID", "Produit", "Quantité", "Prix unitaire", "Montant total", "Date"
        ])

        main_layout.addWidget(self.table)
        self.setLayout(main_layout)

    def load_produits(self):
        self.produits = get_all_produits()
        self.product_combo.clear()

        for produit in self.produits:
            label = (
                f'{produit["nom"]} | Stock: {produit["quantite_stock"]} | '
                f'Prix: {produit["prix"]} DH'
            )
            self.product_combo.addItem(label, produit["id"])

    def load_ventes(self):
        ventes = get_all_ventes()
        self.table.setRowCount(0)

        for row_index, vente in enumerate(ventes):
            self.table.insertRow(row_index)
            self.table.setItem(row_index, 0, QTableWidgetItem(str(vente["id"])))
            self.table.setItem(row_index, 1, QTableWidgetItem(vente["produit_nom"]))
            self.table.setItem(row_index, 2, QTableWidgetItem(str(vente["quantite_vendue"])))
            self.table.setItem(row_index, 3, QTableWidgetItem(str(vente["prix_unitaire"])))
            self.table.setItem(row_index, 4, QTableWidgetItem(str(vente["montant_total"])))
            self.table.setItem(row_index, 5, QTableWidgetItem(vente["date_vente"]))

        self.table.resizeColumnsToContents()

    def enregistrer_vente_action(self):
        produit_id = self.product_combo.currentData()
        quantite = self.quantity_input.value()

        if produit_id is None:
            QMessageBox.warning(self, "Erreur", "Aucun produit disponible.")
            return

        try:
            enregistrer_vente(produit_id, quantite)
            QMessageBox.information(self, "Succès", "Vente enregistrée avec succès.")
            self.quantity_input.setValue(0)
            self.refresh_all()
        except Exception as e:
            QMessageBox.critical(self, "Erreur", str(e))

    def refresh_all(self):
        self.load_produits()
        self.load_ventes()