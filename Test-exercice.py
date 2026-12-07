"""Tests unitaires des exercices 1 et 2 (exécution : python -m unittest -v)."""

import json
import unittest
from datetime import date

from exercice1_employes import Developpeur, Employe, Manager
from exercice2_bibliotheque import Bibliotheque, Document, Livre, Magazine


class TestEmployes(unittest.TestCase):
    def test_employe_standard(self):
        self.assertEqual(Employe("Alice", 2000).calculer_remuneration(), 2000)

    def test_manager_ajoute_la_gratification(self):
        self.assertEqual(Manager("Bob", 2500, 800).calculer_remuneration(), 3300)

    def test_developpeur_python_bonus_500(self):
        dev = Developpeur("Charlie", 2200, "Python")
        self.assertEqual(dev.calculer_remuneration(), 2700)

    def test_developpeur_autre_langage_bonus_300(self):
        dev = Developpeur("Dina", 2200, "Java")
        self.assertEqual(dev.calculer_remuneration(), 2500)

    def test_heritage(self):
        self.assertTrue(issubclass(Manager, Employe))
        self.assertTrue(issubclass(Developpeur, Employe))

    def test_str(self):
        self.assertEqual(str(Employe("Alice", 2000)), "Alice gagne 2000 €")
        self.assertEqual(str(Manager("Bob", 2500, 800)), "Bob gagne 3300 €")
        self.assertEqual(
            str(Developpeur("Charlie", 2200, "Python")), "Charlie gagne 2700 €"
        )

    def test_polymorphisme(self):
        equipe = [
            Employe("Alice", 2000),
            Manager("Bob", 2500, 800),
            Developpeur("Charlie", 2200, "Python"),
        ]
        totaux = [membre.calculer_remuneration() for membre in equipe]
        self.assertEqual(totaux, [2000, 3300, 2700])


class TestBibliotheque(unittest.TestCase):
    def setUp(self):
        self.biblio = Bibliotheque()
        self.livre = Livre("1984", 1949, "George Orwell")
        self.magazine = Magazine("Science & Vie", 2023, 456)
        self.petit_prince = Livre("Le Petit Prince", 1943, "Antoine de Saint-Exupéry")
        for doc in (self.livre, self.magazine, self.petit_prince):
            self.biblio.ajouter(doc)

    def test_heritage(self):
        self.assertTrue(issubclass(Livre, Document))
        self.assertTrue(issubclass(Magazine, Document))

    def test_presenter_livre(self):
        with self.assertStdout("Livre: 1984 par George Orwell (1949)\n"):
            self.livre.presenter()

    def test_presenter_magazine(self):
        with self.assertStdout("Magazine: Science & Vie No. 456 (2023)\n"):
            self.magazine.presenter()

    def test_presenter_document_generique(self):
        with self.assertStdout("Notes (2020)\n"):
            Document("Notes", 2020).presenter()

    def test_est_recent(self):
        annee = date.today().year
        self.assertTrue(Document("Neuf", annee).est_recent())
        self.assertFalse(self.livre.est_recent())

    def test_recherche_insensible_a_la_casse(self):
        resultats = self.biblio.chercher_par_titre("PRINCE")
        self.assertEqual(resultats, [self.petit_prince])

    def test_recherche_sans_resultat(self):
        self.assertEqual(self.biblio.chercher_par_titre("introuvable"), [])

    def test_export_json(self):
        donnees = json.loads(self.biblio.vers_json())
        self.assertEqual(len(donnees), 3)
        self.assertEqual(donnees[0]["type"], "Livre")
        self.assertEqual(donnees[0]["ecrivain"], "George Orwell")
        self.assertEqual(donnees[1]["type"], "Magazine")
        self.assertEqual(donnees[1]["edition"], 456)

    # --- utilitaire : capturer ce qui est affiché avec print ---
    def assertStdout(self, attendu):
        import contextlib
        import io

        test = self

        class _Capture:
            def __enter__(self):
                self.tampon = io.StringIO()
                self.ctx = contextlib.redirect_stdout(self.tampon)
                self.ctx.__enter__()

            def __exit__(self, *exc):
                self.ctx.__exit__(*exc)
                if exc[0] is None:
                    test.assertEqual(self.tampon.getvalue(), attendu)

        return _Capture()


if __name__ == "__main__":
    unittest.main(verbosity=2)