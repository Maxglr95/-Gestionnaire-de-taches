"""Tests unitaires du gestionnaire de tâches."""

import unittest
from gestionnaire import GestionnaireTaches


class TestGestionnaireTaches(unittest.TestCase):
    def setUp(self):
        self.gestionnaire = GestionnaireTaches()

    def test_ajouter_tache(self):
        self.gestionnaire.ajouter("Réviser les maths", "Faire les exercices")
        self.assertEqual(len(self.gestionnaire.afficher()), 1)
        self.assertEqual(self.gestionnaire.afficher()[0].titre, "Réviser les maths")

    def test_refuser_titre_vide(self):
        with self.assertRaises(ValueError):
            self.gestionnaire.ajouter("   ")

    def test_terminer_tache(self):
        self.gestionnaire.ajouter("Faire le TP")
        self.gestionnaire.terminer(1)
        self.assertTrue(self.gestionnaire.afficher()[0].terminee)

    def test_supprimer_tache(self):
        self.gestionnaire.ajouter("Tâche temporaire")
        self.gestionnaire.supprimer(1)
        self.assertEqual(len(self.gestionnaire.afficher()), 0)


if __name__ == "__main__":
    unittest.main()
