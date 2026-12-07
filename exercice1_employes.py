"""Exercice 1 : Gestion des employés (héritage)."""


class Employe:
    """Classe de base : un employé standard."""

    def __init__(self, nom_complet, remuneration_fixe):
        self.nom_complet = nom_complet
        self.remuneration_fixe = remuneration_fixe

    def calculer_remuneration(self):
        """Rémunération totale d'un employé standard = salaire fixe."""
        return self.remuneration_fixe

    def __str__(self):
        return f"{self.nom_complet} gagne {self.calculer_remuneration()} €"


class Manager(Employe):
    """Un manager reçoit une gratification en plus de son salaire fixe."""

    def __init__(self, nom_complet, remuneration_fixe, gratification):
        super().__init__(nom_complet, remuneration_fixe)
        self.gratification = gratification

    def calculer_remuneration(self):
        return self.remuneration_fixe + self.gratification


class Developpeur(Employe):
    """Un développeur reçoit un bonus selon son langage principal."""

    BONUS_PYTHON = 500
    BONUS_AUTRE = 300

    def __init__(self, nom_complet, remuneration_fixe, langage_maitrise):
        super().__init__(nom_complet, remuneration_fixe)
        self.langage_maitrise = langage_maitrise

    def calculer_remuneration(self):
        if self.langage_maitrise == "Python":
            supplement = self.BONUS_PYTHON
        else:
            supplement = self.BONUS_AUTRE
        return self.remuneration_fixe + supplement


def executer_demo():
    equipe = [
        Employe("Alice", 2000),
        Manager("Bob", 2500, 800),
        Developpeur("Charlie", 2200, "Python"),
    ]

    for membre in equipe:
        print(membre)


if __name__ == "__main__":
    executer_demo()