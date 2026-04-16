from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QTableWidget, QTableWidgetItem, QMessageBox,
    QSpinBox, QDoubleSpinBox
)

from models import (
    ajouter_produit,
    get_all_produits,
    rechercher_produits,
    supprimer_produit,
    modifier_produit
)


class ProductWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gestion des produits")
        self.setGeometry(350, 180, 950, 550)
        self.selected_product_id = None
        self.init_ui()
        self.load_data()

    def init_ui(self):
        main_layout = QVBoxLayout()

        form_layout = QHBoxLayout()

        self.nom_input = QLineEdit()
        self.nom_input.setPlaceholderText("Nom du produit")

        self.prix_input = QDoubleSpinBox()
        self.prix_input.setMaximum(999999)
        self.prix_input.setDecimals(2)
        self.prix_input.setPrefix("DH ")

        self.stock_input = QSpinBox()
        self.stock_input.setMaximum(999999)

        self.categorie_input = QLineEdit()
        self.categorie_input.setPlaceholderText("Catégorie")

        self.btn_add = QPushButton("Ajouter")
        self.btn_add.clicked.connect(self.ajouter_produit_action)

        self.btn_update = QPushButton("Modifier")
        self.btn_update.clicked.connect(self.modifier_produit_action)

        self.btn_clear = QPushButton("Vider")
        self.btn_clear.clicked.connect(self.clear_form)

        form_layout.addWidget(QLabel("Nom"))
        form_layout.addWidget(self.nom_input)
        form_layout.addWidget(QLabel("Prix"))
        form_layout.addWidget(self.prix_input)
        form_layout.addWidget(QLabel("Stock"))
        form_layout.addWidget(self.stock_input)
        form_layout.addWidget(QLabel("Catégorie"))
        form_layout.addWidget(self.categorie_input)
        form_layout.addWidget(self.btn_add)
        form_layout.addWidget(self.btn_update)
        form_layout.addWidget(self.btn_clear)

        main_layout.addLayout(form_layout)

        search_layout = QHBoxLayout()

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Rechercher un produit...")

        btn_search = QPushButton("Rechercher")
        btn_search.clicked.connect(self.rechercher_action)

        btn_refresh = QPushButton("Actualiser")
        btn_refresh.clicked.connect(self.load_data)

        search_layout.addWidget(self.search_input)
        search_layout.addWidget(btn_search)
        search_layout.addWidget(btn_refresh)

        main_layout.addLayout(search_layout)

        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels([
            "ID", "Nom", "Prix", "Stock", "Catégorie", "Date ajout"
        ])
        self.table.cellClicked.connect(self.selectionner_produit)
        main_layout.addWidget(self.table)

        btn_delete = QPushButton("Supprimer le produit sélectionné")
        btn_delete.clicked.connect(self.supprimer_action)
        main_layout.addWidget(btn_delete)

        self.setLayout(main_layout)

    def load_data(self):
        produits = get_all_produits()
        self.populate_table(produits)

    def populate_table(self, produits):
        self.table.setRowCount(0)

        for row_index, produit in enumerate(produits):
            self.table.insertRow(row_index)
            self.table.setItem(row_index, 0, QTableWidgetItem(str(produit["id"])))
            self.table.setItem(row_index, 1, QTableWidgetItem(produit["nom"]))
            self.table.setItem(row_index, 2, QTableWidgetItem(str(produit["prix"])))
            self.table.setItem(row_index, 3, QTableWidgetItem(str(produit["quantite_stock"])))
            self.table.setItem(row_index, 4, QTableWidgetItem(produit["categorie"] or ""))
            self.table.setItem(row_index, 5, QTableWidgetItem(produit["date_ajout"]))

        self.table.resizeColumnsToContents()

    def ajouter_produit_action(self):
        nom = self.nom_input.text().strip()
        prix = self.prix_input.value()
        stock = self.stock_input.value()
        categorie = self.categorie_input.text().strip()

        if not nom:
            QMessageBox.warning(self, "Erreur", "Le nom du produit est obligatoire.")
            return

        try:
            ajouter_produit(nom, prix, stock, categorie)
            QMessageBox.information(self, "Succès", "Produit ajouté avec succès.")
            self.clear_form()
            self.load_data()
        except Exception as e:
            QMessageBox.critical(self, "Erreur", str(e))

    def modifier_produit_action(self):
        if self.selected_product_id is None:
            QMessageBox.warning(self, "Erreur", "Veuillez sélectionner un produit à modifier.")
            return

        nom = self.nom_input.text().strip()
        prix = self.prix_input.value()
        stock = self.stock_input.value()
        categorie = self.categorie_input.text().strip()

        if not nom:
            QMessageBox.warning(self, "Erreur", "Le nom du produit est obligatoire.")
            return

        try:
            modifier_produit(self.selected_product_id, nom, prix, stock, categorie)
            QMessageBox.information(self, "Succès", "Produit modifié avec succès.")
            self.clear_form()
            self.load_data()
        except Exception as e:
            QMessageBox.critical(self, "Erreur", str(e))

    def rechercher_action(self):
        mot_cle = self.search_input.text().strip()
        produits = rechercher_produits(mot_cle)
        self.populate_table(produits)

    def supprimer_action(self):
        selected_row = self.table.currentRow()

        if selected_row == -1:
            QMessageBox.warning(self, "Erreur", "Veuillez sélectionner un produit.")
            return

        produit_id = int(self.table.item(selected_row, 0).text())

        reply = QMessageBox.question(
            self,
            "Confirmation",
            "Voulez-vous vraiment supprimer ce produit ?",
            QMessageBox.Yes | QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            try:
                supprimer_produit(produit_id)
                QMessageBox.information(self, "Succès", "Produit supprimé avec succès.")
                self.clear_form()
                self.load_data()
            except Exception as e:
                QMessageBox.critical(self, "Erreur", str(e))

    def selectionner_produit(self, row, column):
        self.selected_product_id = int(self.table.item(row, 0).text())
        nom = self.table.item(row, 1).text()
        prix = float(self.table.item(row, 2).text())
        stock = int(self.table.item(row, 3).text())
        categorie = self.table.item(row, 4).text()

        self.nom_input.setText(nom)
        self.prix_input.setValue(prix)
        self.stock_input.setValue(stock)
        self.categorie_input.setText(categorie)

    def clear_form(self):
        self.selected_product_id = None
        self.nom_input.clear()
        self.prix_input.setValue(0)
        self.stock_input.setValue(0)
        self.categorie_input.clear()