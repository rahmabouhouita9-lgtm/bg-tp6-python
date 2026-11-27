import json#module json (slides 33-49)

#liste de dictionnaires (slide 40)
students = [
    (1000, "JOHN", "DOE", 14, 5),
    (2000, "BOB", "CARLTON", 7, 1),
    (3000, "RAYANE", "SMITH", 13, 3)
]
#declaration des fonctions A B C (slide 40-41)
def B(note: float) -> bool:
    return note >= 10
#fonction qui calcule le resultat de chaque etudiant
def A(students: list) -> str:
    return json.dumps([
        {"mat": s[0], "result": "ADMIS" if B((s[3] + s[4]) / 2) else "AJOURNE"}#les operations sont faites sur les notes de chaque etudiant(slide 34)
        for s in students#boucle  for qui parcourt la liste des etudiants(slide 37-38)
    ])
#fonction qui affiche le resultat de chaque etudiant
def C(students: list) -> None:
    for s in students:
        resultat = "ADMIS" if B((s[3] + s[4]) / 2) else "AJOURNE"
        print(f"{s[0]}: {resultat}")

print(A(students))
C(students)
