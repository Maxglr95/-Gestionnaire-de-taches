"""Modèle représentant une tâche."""


class Tache:
    def __init__(self, titre, description=""):
        self.titre = titre.strip()
        self.description = description.strip()
        self.terminee = False

    def terminer(self):
        """Marque la tâche comme terminée."""
        self.terminee = True

    def __str__(self):
        statut = "✓" if self.terminee else " "
        details = f" — {self.description}" if self.description else ""
        return f"[{statut}] {self.titre}{details}"
