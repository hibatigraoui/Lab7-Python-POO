from datetime import datetime
import copy


# Mixin pour valider le titre
class ValidationMixin:

    def valider_titre(self):
        if not isinstance(self.titre, str) or not self.titre.strip():
            raise ValueError("Le titre est obligatoire et ne doit pas être vide.")


# Mixin pour conserver l'historique
class HistoriqueMixin:

    def initialiser_historique(self):
        self.historique = []

    def enregistrer_historique(self):
        ancienne_version = copy.deepcopy(self.description)
        self.historique.append(ancienne_version)


# Mixin pour journaliser les actions
class JournalisationMixin:

    def journaliser(self, message):
        date = datetime.now()
        print(f"[Journal] {date} : {message}")


# Classe principale Tache
class Tache(ValidationMixin, HistoriqueMixin, JournalisationMixin):

    def __init__(self, titre, description):
        self.titre = titre
        self.description = description
        self.date_creation = datetime.now()

        # Vérifier le titre
        self.valider_titre()

        # Initialiser l'historique
        self.initialiser_historique()

        # Journaliser la création
        self.journaliser(f"Création de la tâche '{self.titre}'")

    # Modifier la description
    def mettre_a_jour(self, description):

        if not isinstance(description, str) or not description.strip():
            raise ValueError("La description ne doit pas être vide.")

        # Enregistrer l'ancienne description
        self.enregistrer_historique()

        # Modifier la description
        self.description = description

        # Journaliser la modification
        self.journaliser(f"Modification de la tâche '{self.titre}'")

    # Afficher l'historique
    def afficher_historique(self):
        print("\n===== HISTORIQUE DES MODIFICATIONS =====")

        if not self.historique:
            print("Aucune modification enregistrée.")
        else:
            for i, ancienne_description in enumerate(self.historique, start=1):
                print(f"Version {i} : {ancienne_description}")


if __name__ == "__main__":

    # Création d'une tâche
    tache = Tache("Projet Python", "Créer les classes principales")

    # Première modification
    tache.mettre_a_jour("Ajouter les mixins")

    # Deuxième modification
    tache.mettre_a_jour("Ajouter les tests unitaires")

    # Afficher les informations
    print("\n===== INFORMATIONS DE LA TÂCHE =====")
    print("Titre :", tache.titre)
    print("Description actuelle :", tache.description)
    print("Date de création :", tache.date_creation)

    # Afficher l'historique
    tache.afficher_historique()
