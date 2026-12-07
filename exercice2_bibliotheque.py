"""Exercice 2 : Bibliothèque (héritage) + pistes d'extension."""

import json
from datetime import date


class Document:
    """Classe de base : un document de la bibliothèque."""

    def __init__(self, intitule, annee_parution):
        self.intitule = intitule
        self.annee_parution = annee_parution

    def presenter(self):
        print(f"{self.intitule} ({self.annee_parution})")

    def est_recent(self, nb_annees=5):
        """Vrai si le document a été publié dans les `nb_annees` dernières années."""
        return date.today().year - self.annee_parution <= nb_annees

    def vers_dict(self):
        return {
            "type": type(self).__name__,
            "intitule": self.intitule,
            "annee_parution": self.annee_parution,
        }


class Livre(Document):
    def __init__(self, intitule, annee_parution, ecrivain):
        super().__init__(intitule, annee_parution)
        self.ecrivain = ecrivain

    def presenter(self):
        print(f"Livre: {self.intitule} par {self.ecrivain} ({self.annee_parution})")

    def vers_dict(self):
        donnees = super().vers_dict()
        donnees["ecrivain"] = self.ecrivain
        return donnees


class Magazine(Document):
    def __init__(self, intitule, annee_parution, edition):
        super().__init__(intitule, annee_parution)
        self.edition = edition

    def presenter(self):
        print(f"Magazine: {self.intitule} No. {self.edition} ({self.annee_parution})")

    def vers_dict(self):
        donnees = super().vers_dict()
        donnees["edition"] = self.edition
        return donnees


class Bibliotheque:
    """Collection de documents (livres et magazines)."""

    def __init__(self):
        self.catalogue = []

    def ajouter(self, document):
        self.catalogue.append(document)

    def presenter_tout(self):
        for document in self.catalogue:
            document.presenter()

    def chercher_par_titre(self, mot_cle):
        """Retourne les documents dont l'intitulé contient `mot_cle` (sans tenir compte de la casse)."""
        mot_cle = mot_cle.lower()
        return [d for d in self.catalogue if mot_cle in d.intitule.lower()]

    def vers_json(self):
        return json.dumps(
            [d.vers_dict() for d in self.catalogue],
            ensure_ascii=False,
            indent=2,
        )


def executer_demo():
    biblio = Bibliotheque()
    biblio.ajouter(Livre("1984", 1949, "George Orwell"))
    biblio.ajouter(Magazine("Science & Vie", 2023, 456))
    biblio.ajouter(Livre("Le Petit Prince", 1943, "Antoine de Saint-Exupéry"))

    # Affichage de la collection mixte
    biblio.presenter_tout()

    # Pistes d'extension
    print("\nRecherche 'prince' :")
    for trouve in biblio.chercher_par_titre("prince"):
        trouve.presenter()

    print("\nDocuments récents :")
    for document in biblio.catalogue:
        if document.est_recent():
            document.presenter()

    print("\nExport JSON :")
    print(biblio.vers_json())


if __name__ == "__main__":
    executer_demo()