import os
from openpyxl import Workbook
from models import get_all_produits, get_all_ventes

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
REPORTS_DIR = os.path.join(BASE_DIR, "reports")


def generer_rapport_excel():
    os.makedirs(REPORTS_DIR, exist_ok=True)

    produits = get_all_produits()
    ventes = get_all_ventes()

    wb = Workbook()

    # Feuille Produits
    ws_produits = wb.active
    ws_produits.title = "Produits"
    ws_produits.append(["ID", "Nom", "Prix", "Stock", "Catégorie", "Date ajout"])

    for produit in produits:
        ws_produits.append([
            produit["id"],
            produit["nom"],
            produit["prix"],
            produit["quantite_stock"],
            produit["categorie"],
            produit["date_ajout"]
        ])

    # Feuille Ventes
    ws_ventes = wb.create_sheet("Ventes")
    ws_ventes.append(["ID", "Produit", "Quantité", "Prix unitaire", "Montant total", "Date"])

    chiffre_affaires = 0
    for vente in ventes:
        ws_ventes.append([
            vente["id"],
            vente["produit_nom"],
            vente["quantite_vendue"],
            vente["prix_unitaire"],
            vente["montant_total"],
            vente["date_vente"]
        ])
        chiffre_affaires += vente["montant_total"]

    # Feuille Statistiques
    ws_stats = wb.create_sheet("Statistiques")
    ws_stats.append(["Indicateur", "Valeur"])
    ws_stats.append(["Nombre total de produits", len(produits)])
    ws_stats.append(["Nombre total de ventes", len(ventes)])
    ws_stats.append(["Chiffre d'affaires total", chiffre_affaires])

    for sheet in wb.worksheets:
        for column_cells in sheet.columns:
            max_length = 0
            column_letter = column_cells[0].column_letter
            for cell in column_cells:
                cell_value = "" if cell.value is None else str(cell.value)
                if len(cell_value) > max_length:
                    max_length = len(cell_value)
            sheet.column_dimensions[column_letter].width = max_length + 2

    file_path = os.path.join(REPORTS_DIR, "rapport_ventes_stock.xlsx")
    wb.save(file_path)

    return file_path