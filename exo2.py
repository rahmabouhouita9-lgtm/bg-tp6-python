import json  #module json (slides 33-49)

#liste de dictionnaires (slides 31-32)
C = [
    {"nom": "compte1", "solde": 1000},
    {"nom": "compte2", "solde": 500},
    {"nom": "compte3", "solde": 3000}
]
#fonction qui prepare un compte au format demande (slides 40-41)
def formater(c: dict) -> dict:
    return {"compte": c["nom"], "solde": c["solde"]}  #acces au dictionnaire (slide 31)
#fonction qui depose une somme (montant positif)
def deposer(c: dict, somme: float) -> str:
    if somme <= 0:  #condition (slides 34-35)
        raise ValueError("Le montant doit etre positif")
    c["solde"] += somme  #modification du dictionnaire (slides 31-34-40)
    return json.dumps(formater(c))  #encodage en JSON (slide 33)
#fonction qui retire une somme (montant positif et solde suffisant)
def retirer(c: dict, somme: float) -> str:
    if somme <= 0:
        raise ValueError("Le montant doit etre positif")
    if somme > c["solde"]:
        raise ValueError("Solde insuffisant")
    c["solde"] -= somme  #decrementation (slide 34)
    return json.dumps(formater(c))
#fonction qui affiche le solde total
def afficher(c: list) -> str:
    total = sum(compte["solde"] for compte in c)  #parcours de la liste
    print(f"Solde total : {total}")  #f-string (slide 55)
    return json.dumps({"total": total})
#fonction qui retourne les comptes avec solde >= 1000
def filtre1000(c: list) -> str:
    return json.dumps([formater(compte) for compte in c if compte["solde"] >= 1000])  #liste comprehension (slide 39)
#fonction qui trie les comptes par solde decroissant
def trier(c: list) -> str:
    tries = sorted(c, key=lambda compte: compte["solde"], reverse=True)  #sorted et lambda (slide 42)
    return json.dumps([formater(compte) for compte in tries])

#appel des fonctions (slide 40)
print(deposer(C[0], 200))
print(retirer(C[1], 100))
print(afficher(C))
print(filtre1000(C))
print(trier(C))