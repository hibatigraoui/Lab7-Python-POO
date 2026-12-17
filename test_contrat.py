import unittest
import json
from contrat import Contrat


class TestContrat(unittest.TestCase):

    def setUp(self):
        self.contrat = Contrat(1, "Initial")

    # Tester la création
    def test_creation(self):
        self.assertEqual(self.contrat.id, 1)
        self.assertEqual(self.contrat.description, "Initial")

    # Tester la modification
    def test_modifier(self):
        self.contrat.modifier("Révisé")
        self.assertEqual(self.contrat.description, "Révisé")

    # Tester l'historique
    def test_historique(self):
        self.contrat.modifier("Révisé")

        self.assertEqual(len(self.contrat.historique), 1)
        self.assertEqual(
            self.contrat.historique[0]["description"],
            "Initial"
        )

    # Tester la conversion JSON
    def test_to_json(self):
        resultat = self.contrat.to_json()
        donnees = json.loads(resultat)

        self.assertEqual(donnees["id"], 1)
        self.assertEqual(donnees["description"], "Initial")

    # Tester le chargement JSON
    def test_from_json(self):
        texte = '{"id": 2, "description": "Contrat test"}'

        nouveau = Contrat.from_json(texte)

        self.assertEqual(nouveau.id, 2)
        self.assertEqual(nouveau.description, "Contrat test")

    # Tester une description vide
    def test_description_vide(self):
        with self.assertRaises(ValueError):
            self.contrat.modifier("")

    # Tester une description invalide
    def test_description_invalide(self):
        with self.assertRaises(ValueError):
            self.contrat.modifier(None)


if __name__ == "__main__":
    unittest.main()
