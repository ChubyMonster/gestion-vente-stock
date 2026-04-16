from datetime import datetime
from database import get_connection


# =========================
# PRODUITS
# =========================

def ajouter_produit(nom, prix, quantite_stock, categorie):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO produits (nom, prix, quantite_stock, categorie, date_ajout)
        VALUES (?, ?, ?, ?, ?)
    """, (
        nom,
        float(prix),
        int(quantite_stock),
        categorie,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()


def get_all_produits():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM produits ORDER BY id DESC")
    produits = cursor.fetchall()

    conn.close()
    return produits


def rechercher_produits(mot_cle):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM produits
        WHERE nom LIKE ? OR categorie LIKE ?
        ORDER BY id DESC
    """, (f"%{mot_cle}%", f"%{mot_cle}%"))

    produits = cursor.fetchall()
    conn.close()
    return produits


def supprimer_produit(produit_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM produits WHERE id = ?", (produit_id,))

    conn.commit()
    conn.close()


def modifier_produit(produit_id, nom, prix, quantite_stock, categorie):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE produits
        SET nom = ?, prix = ?, quantite_stock = ?, categorie = ?
        WHERE id = ?
    """, (nom, float(prix), int(quantite_stock), categorie, produit_id))

    conn.commit()
    conn.close()


def get_produit_by_id(produit_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM produits WHERE id = ?", (produit_id,))
    produit = cursor.fetchone()

    conn.close()
    return produit


# =========================
# VENTES
# =========================

def enregistrer_vente(produit_id, quantite_vendue):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM produits WHERE id = ?", (produit_id,))
    produit = cursor.fetchone()

    if produit is None:
        conn.close()
        raise ValueError("Produit introuvable.")

    quantite_vendue = int(quantite_vendue)

    if quantite_vendue <= 0:
        conn.close()
        raise ValueError("La quantité vendue doit être supérieure à 0.")

    stock_actuel = produit["quantite_stock"]
    prix_unitaire = produit["prix"]

    if quantite_vendue > stock_actuel:
        conn.close()
        raise ValueError("Stock insuffisant.")

    montant_total = quantite_vendue * prix_unitaire
    nouveau_stock = stock_actuel - quantite_vendue

    cursor.execute("""
        INSERT INTO ventes (produit_id, quantite_vendue, prix_unitaire, montant_total, date_vente)
        VALUES (?, ?, ?, ?, ?)
    """, (
        produit_id,
        quantite_vendue,
        prix_unitaire,
        montant_total,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    cursor.execute("""
        UPDATE produits
        SET quantite_stock = ?
        WHERE id = ?
    """, (nouveau_stock, produit_id))

    conn.commit()
    conn.close()


def get_all_ventes():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            v.id,
            p.nom AS produit_nom,
            v.quantite_vendue,
            v.prix_unitaire,
            v.montant_total,
            v.date_vente
        FROM ventes v
        JOIN produits p ON v.produit_id = p.id
        ORDER BY v.id DESC
    """)

    ventes = cursor.fetchall()
    conn.close()
    return ventes