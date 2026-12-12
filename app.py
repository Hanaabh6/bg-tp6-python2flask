# modules de Flask (slides 98, 113)
from flask import Flask, render_template, request, redirect
# importe le module json( slide 33)
import json
# crée l'application Flask(slide 99)
app = Flask(__name__)
# Liste de dictionnaire(slides 31 et 32)
persons = [
    {"nom": "nom1", "prenom": "prenom1", "points": 5},
    {"nom": "nom2", "prenom": "prenom2", "points": 10},
    {"nom": "nom3", "prenom": "prenom3", "points": 15}
]
# Fonction pour calculer le total des points(slide 41)
def calculerPoints():
    total = 0
    # Boucle for (slide 38)
    for person in persons:
        total = total + person["points"]
    return total
# Route de la page principale(slides 105 à 108)
@app.route("/")
def index():
    lignes = len(persons)
    points = calculerPoints()
# retourne le template avec ses variables(slide113 et 126)
    return render_template("index.html", persons=persons, lignes=lignes, points=points)

# Route qui affiche le formulaire d'ajout(slide 113)
@app.route("/formAdd")
def formAdd():

    return render_template("formAdd.html")
# Route qui reçoit les données en POST (slide 132)
@app.route("/addPerson", methods=["POST"])
def addPerson():
    nom = request.form["nom"]
    prenom = request.form["prenom"]
# convertit le texte reçu en nombre(slide 132)
    points = int(request.form["points"])
# Ajout d'un dictionnaire dans la liste(slides 26 et 32)
    persons.append({"nom": nom, "prenom": prenom, "points": points})
# Retour à la page principal
    return redirect("/")

# Route qui affiche le formulaire de suppression (slide 113)
@app.route("/formDelete")
def formDelete():
    return render_template("formDelete.html")
# Route de suppression en POST (slide 132)
@app.route("/deletePerson", methods=["POST"])
def deletePerson():
# recuperation par id 
    identifiant = int(request.form["id"])
    if identifiant >= 1 and identifiant <= len(persons):
        persons.pop(identifiant - 1)
    return redirect("/")
# Route qui affiche les données en JSON(slide 33)
@app.route("/dataJson")
def dataJson():
    donnees = {"data": persons, "lignes": len(persons), "points": calculerPoints()}
# Conversion du dictionnaire en JSON(slide 33)
    contenu = json.dumps(donnees)
    print(contenu)
    return render_template("dataJson.html", contenu=contenu)
# Lancement du SERVEUR(slides 98,99,100)
if __name__ == "__main__":
    app.run(debug=True)