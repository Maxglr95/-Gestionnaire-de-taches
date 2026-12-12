"""Fonctions de gestion de la liste de tâches."""

from tache import Tache


class GestionnaireTaches:
    def __init__(self):
        self.taches = []

    def ajouter(self, titre, description=""):
        if not titre.strip():
            raise ValueError("Le titre ne peut pas être vide.")
        tache = Tache(titre, description)
        self.taches.append(tache)
        return tache

    def afficher(self):
        return self.taches

    def terminer(self, numero):
        if numero < 1 or numero > len(self.taches):
            raise IndexError("Numéro de tâche invalide.")
        self.taches[numero - 1].terminer()

    def supprimer(self, numero):
        if numero < 1 or numero > len(self.taches):
            raise IndexError("Numéro de tâche invalide.")
        return self.taches.pop(numero - 1)
