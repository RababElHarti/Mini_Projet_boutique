import mysql.connector
from models import Produit, Client


def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="boutique"
    )


def ajouter_produit(nom, prix):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO produit (nom, prix) VALUES (%s, %s)", (nom, prix))
    conn.commit()
    conn.close()


def lister_produits():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM produit")
    produits = [Produit(*row) for row in cur.fetchall()]
    conn.close()
    return produits


def modifier_prix_produit(id_produit, nouveau_prix):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "UPDATE produit SET prix=%s WHERE id=%s",
        (nouveau_prix, id_produit)
    )
    conn.commit()
    conn.close()


def ajouter_client(nom, email):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO client (nom, email) VALUES (%s, %s)", (nom, email))
    conn.commit()
    conn.close()


def lister_clients():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM client")
    clients = [Client(*row) for row in cur.fetchall()]
    conn.close()
    return clients


def rechercher_client_par_email(email):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM client WHERE email=%s", (email,))
    row = cur.fetchone()
    conn.close()
    return Client(*row) if row else None
