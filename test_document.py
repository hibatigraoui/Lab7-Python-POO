import unittest
import json
from document import Document


class TestDocument(unittest.TestCase):

    def setUp(self):
        self.doc = Document("Rapport", "Contenu important")

    # Tester la création du document
    def test_creation(self):
        self.assertEqual(self.doc.titre, "Rapport")
        self.assertEqual(self.doc.contenu, "Contenu important")

    # Tester la validation
    def test_validation(self):
        self.assertTrue(self.doc.valider())

    # Tester un titre vide
    def test_titre_vide(self):
        doc = Document("", "Contenu")
        with self.assertRaises(ValueError):
            doc.valider()

    # Tester un contenu vide
    def test_contenu_vide(self):
        doc = Document("Rapport", "")
        with self.assertRaises(ValueError):
            doc.valider()

    # Tester la sauvegarde
    def test_sauvegarder(self):
        self.doc.sauvegarder()
        self.assertEqual(len(self.doc.historique), 1)

    # Tester la conversion JSON
    def test_to_json(self):
        resultat = self.doc.to_json()
        donnees = json.loads(resultat)

        self.assertEqual(donnees["titre"], "Rapport")
        self.assertEqual(donnees["contenu"], "Contenu important")

    # Tester l'historique
    def test_historique(self):
        self.doc.ajouter_action("Création")
        self.assertEqual(len(self.doc.historique), 1)


if __name__ == "__main__":
    unittest.main()
