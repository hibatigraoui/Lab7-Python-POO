import unittest
from tache import Tache


class TestTache(unittest.TestCase):

    def setUp(self):
        self.tache = Tache("Projet Python", "Créer les classes")

    # Tester la création
    def test_creation(self):
        self.assertEqual(self.tache.titre, "Projet Python")
        self.assertEqual(self.tache.description, "Créer les classes")
        self.assertIsNotNone(self.tache.date_creation)

    # Tester la validation du titre
    def test_titre_vide(self):
        with self.assertRaises(ValueError):
            Tache("", "Description")

    # Tester un titre avec des espaces
    def test_titre_espaces(self):
        with self.assertRaises(ValueError):
            Tache("   ", "Description")

    # Tester la modification
    def test_mettre_a_jour(self):
        self.tache.mettre_a_jour("Nouvelle description")
        self.assertEqual(
            self.tache.description,
            "Nouvelle description"
        )

    # Tester l'historique
    def test_historique(self):
        self.tache.mettre_a_jour("Version 2")
        self.tache.mettre_a_jour("Version 3")

        self.assertEqual(len(self.tache.historique), 2)
        self.assertEqual(
            self.tache.historique[0],
            "Créer les classes"
        )
        self.assertEqual(
            self.tache.historique[1],
            "Version 2"
        )

    # Tester une description vide
    def test_description_vide(self):
        with self.assertRaises(ValueError):
            self.tache.mettre_a_jour("")

    # Tester une description invalide
    def test_description_invalide(self):
        with self.assertRaises(ValueError):
            self.tache.mettre_a_jour(None)


if __name__ == "__main__":
    unittest.main()
