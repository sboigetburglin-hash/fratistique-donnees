"""Contrôle donnees.json avec les mêmes règles que l'application. Un fichier refusé ici serait ignoré par l'appli."""
import datetime
import json
import sys

d = json.load(open("donnees.json", encoding="utf-8"))
erreurs = []


def controle(ok, message):
    if not ok:
        erreurs.append(message)


controle(d["version"] == 1, "La version doit rester à 1.")
jour = datetime.date.fromisoformat(d["miseAJour"])
controle(jour <= datetime.date.today() + datetime.timedelta(days=1), "miseAJour est dans le futur.")
for cote in ("depenses", "recettes"):
    postes = d["budget"][cote]["postes"]
    ecart = abs(sum(p["montant"] for p in postes) - d["budget"][cote]["total"])
    controle(postes and ecart <= 1000, f"{cote} : les postes ne correspondent pas au total (écart {ecart} €).")
    controle(all(p["montant"] > 0 for p in postes), f"{cote} : un poste est nul ou négatif.")
liste = d["entreprises"]["liste"]
controle(len(liste) >= 10, "La liste des entreprises est incomplète.")
controle(all(e["valeur"] > 0 and e["ventes"] > 0 for e in liste), "Une entreprise a une valeur invalide.")
controle(len({e["nom"] for e in liste}) == len(liste), "Une entreprise est en double.")
for e in erreurs:
    print("ERREUR :", e)
print(f"{len(liste)} entreprises, budget {d['budget']['annee']}, mise à jour du {jour}")
sys.exit(bool(erreurs))
