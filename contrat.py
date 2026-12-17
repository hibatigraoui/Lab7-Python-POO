import json
from datetime import datetime


# Mixin pour la conversion JSON
class Serializable:

    def to_json(self):
        donnees = {
            "id": self.id,
            "description": self.description
        }
        return json.dumps(donnees, ensure_ascii=False)

    @classmethod
    def from_json(cls, json_str):
        donnees = json.loads(json_str)
        return cls(**donnees)


# Mixin pour conserver l'historique
class Historisable:

    def __init__(self):
        self.historique = []

    def enregistrer_etat(self):
        etat = {
            "id": self.id,
            "description": self.description
        }

        self.historique.append(etat.copy())


# Mixin pour journaliser les actions
class Journalisable:

    def journaliser(self, message):
        print(f"[Journal] {datetime.now()}: {message}")


# Mixin pour enregistrer la date et l'heure
class Horodatable:

    def horodatage(self):
        return datetime.now()


# Classe principale Contrat
class Contrat(Serializable, Historisable, Journalisable, Horodatable):

    def __init__(self, id, description):
        Historisable.__init__(self)
        self.id = id
        self.description = description

    def modifier(self, nouvelle_desc):

        if not isinstance(nouvelle_desc, str) or not nouvelle_desc.strip():
            raise ValueError("La nouvelle description est obligatoire.")

        # Enregistrer l'ancien état
        self.enregistrer_etat()

        # Journaliser la modification
        self.journaliser(f"Modification du contrat {self.id}")

        # Modifier la description
        self.description = nouvelle_desc

        # Afficher la date de modification
        print("Date de modification :", self.horodatage())


if __name__ == "__main__":

    # Création d'un contrat
    c = Contrat(1, "Initial")

    # Modification du contrat
    c.modifier("Révisé")

    # Affichage JSON
    print("\n===== CONVERSION JSON =====")
    print(c.to_json())

    # Affichage de l'historique
    print("\n===== HISTORIQUE =====")
    print(c.historique)

    # Chargement depuis JSON
    print("\n===== CHARGEMENT JSON =====")
    texte = c.to_json()
    nouveau_contrat = Contrat.from_json(texte)
    print(nouveau_contrat.to_json())
