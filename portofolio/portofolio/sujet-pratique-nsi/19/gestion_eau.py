# ------------------------------------
# gestion_eau.py
# Programme de contrôle des réservoirs
# ------------------------------------
from donnees import reservoirs

# Question 1 : écrire la fonction est_en_penurie
def est_en_penurie(reservoirs, nom):
    for r in reservoirs:
        if r["nom"] == nom:
            taux = r["volume"] / r["capacite"]
            return taux < 0.2

# Question 2 : écrire la fonction volume_par_district
def volume_par_district(reservoirs):
    dico = {}
    for r in reservoirs:
        district = r["district"]
        volume = r["volume"]

        if district not in dico:
            dico[district] = 0

        dico[district] += volume

    return dico
# Question 3


def volume_moyen(reservoirs):
    """
    Renvoie le volume moyen d'eau disponible dans les réservoirs.
    """
    somme_totale = 0
    for r in reservoirs:
        somme_totale += r["volume"]
    moyenne = somme_totale / len(reservoirs)
    return moyenne
def test_volume_moyen():
    # Test 1 : liste non vide
    assert len(reservoirs) > 0

# Test 2 : moyenne <= max capacité
    assert volume_moyen(reservoirs) <= max(r["capacite"] for r in reservoirs)

# Test 3 : cas simple
    test_res = [
        {"nom": "A", "capacite": 100, "volume": 50, "district": "X"},
        {"nom": "B", "capacite": 100, "volume": 50, "district": "X"}
    ]
    assert volume_moyen(test_res) == 50
# Question 4


def taux_remplissage(reservoir, changement=0):
    """
    Renvoie le taux de remplissage du réservoir (en pourcentage),
    en tenant compte d'un changement éventuel du volume.
    Attention : le changement n'est pas effectif, il est hypothétique.
    - changement > 0 : ajout d'eau
    - changement < 0 : retrait d'eau
    - changement = 0 (par défaut) : taux de remplissage réel
    """
    volume_modifie = reservoir["volume"] + changement
    capacite = reservoir["capacite"]

    # On évite de dépasser les limites physiques
    if volume_modifie < 0:
        volume_modifie = 0
    if volume_modifie > capacite:
        volume_modifie = capacite

    return volume_modifie * 100 / capacite


def liste_districts(reservoirs):
    """
    Renvoie la liste des districts présents dans les données.
    """
    liste = []
    for r in reservoirs:
        if (r["district"] not in liste):
            liste.append(r["district"])
    return liste


def reservoirs_par_district(reservoirs):
    """
    Renvoie un dictionnaire associant chaque district à la liste
    des réservoirs qui s’y trouvent.
    """
    liste_rpd = {}
    for r in reservoirs:
        district = r["district"]
        if district not in liste_rpd:
            liste_rpd[district] = []
        liste_rpd[district].append(r)
    return liste_rpd
