from datetime import datetime
import json
from abc import ABC, abstractmethod


# Mixin pour enregistrer la date et l'heure
class Horodatable:
    def horodatage(self):
        date = datetime.now()
        print(f"[LOG] Action à {date}")
        return date


# Mixin pour valider le document
class Validable:
    def valider(self):
        if not self.titre:
            raise ValueError("Titre manquant")

        if not self.contenu:
            raise ValueError("Contenu manquant")

        print("Validation OK")
        return True


# Mixin pour convertir le document en JSON
class Serializable:
    def to_json(self):
        donnees = {
            "titre": self.titre,
            "contenu": self.contenu
        }
        return json.dumps(donnees, ensure_ascii=False)


# Mixin pour conserver l'historique
class Historisable:
    def initialiser_historique(self):
        self.historique = []

    def ajouter_action(self, action):
        date = datetime.now()
        self.historique.append({
            "action": action,
            "date": str(date)
        })

    def afficher_historique(self):
        for element in self.historique:
            print(element["action"], "-", element["date"])


# Classe principale Document
class Document(Horodatable, Validable, Serializable, Historisable):

    def __init__(self, titre, contenu):
        self.titre = titre
        self.contenu = contenu
        self.initialiser_historique()

    def sauvegarder(self):
        self.horodatage()
        self.valider()
        self.ajouter_action("Document sauvegardé")
        print(f"Document '{self.titre}' sauvegardé.")

# Exemple d'utilisation
if __name__ == "__main__":

    doc = Document("Rapport", "Contenu important")

    print("===== SAUVEGARDE =====")
    doc.sauvegarder()

    print("\n===== CONVERSION JSON =====")
    print(doc.to_json())

    print("\n===== HISTORIQUE =====")
    doc.afficher_historique()
