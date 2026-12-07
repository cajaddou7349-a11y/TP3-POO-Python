# Exercices Python : Héritage

Deux exercices de programmation orientée objet en Python pour mettre en pratique l'héritage, la redéfinition de méthodes et l'appel à `super()`.

## Contenu

| Fichier | Description |
|---|---|
| `exercice1_employes.py` | Gestion des employés : `Employe`, `Manager`, `Developpeur` |
| `exercice2_bibliotheque.py` | Bibliothèque : `Document`, `Livre`, `Magazine`, `Bibliotheque` |
| `test_exercices.py` | Tests unitaires des deux exercices |

## Prérequis

- Python 3.8 ou plus récent
- Aucune bibliothèque externe (seuls `json` et `datetime` de la bibliothèque standard sont utilisés)

## Exécution

```bash
python exercice1_employes.py
python exercice2_bibliotheque.py
```

## Exercice 1 : Gestion des employés

### Hiérarchie des classes

```
Employe (nom_complet, remuneration_fixe)
├── Manager       (+ gratification)
└── Developpeur   (+ langage_maitrise)
```

### Règles de calcul

- **Employe** : rémunération = salaire fixe
- **Manager** : rémunération = salaire fixe + gratification
- **Developpeur** : rémunération = salaire fixe + 500 € si le langage est Python, sinon + 300 €

### Sortie attendue

```
Alice gagne 2000 €
Bob gagne 3300 €
Charlie gagne 2700 €
```

### Notions illustrées

- `super().__init__()` pour réutiliser le constructeur de la classe parente
- Redéfinition de la méthode `calculer_remuneration()` dans chaque sous-classe
- `__str__` défini une seule fois dans `Employe`, qui s'adapte à chaque type grâce au polymorphisme

## Exercice 2 : Bibliothèque

### Hiérarchie des classes

```
Document (intitule, annee_parution)
├── Livre      (+ ecrivain)
└── Magazine   (+ edition)

Bibliotheque (catalogue : liste de Document)
```

### Sortie attendue (affichage de base)

```
Livre: 1984 par George Orwell (1949)
Magazine: Science & Vie No. 456 (2023)
Livre: Le Petit Prince par Antoine de Saint-Exupéry (1943)
```

### Extensions incluses

- `Document.est_recent(nb_annees=5)` : indique si le document a été publié récemment
- `Bibliotheque.chercher_par_titre(mot_cle)` : recherche par mot-clé, insensible à la casse
- `Bibliotheque.vers_json()` : export du catalogue en JSON, via `vers_dict()` redéfinie dans chaque sous-classe

## Tests

Les tests unitaires (`unittest`, bibliothèque standard) sont dans `test_exercices.py` : 15 tests qui vérifient les calculs de rémunération, l'héritage, les affichages, la recherche et l'export JSON.

```bash
python -m unittest -v
```

## Correspondance des noms avec l'énoncé

Les noms de classes sont ceux de l'énoncé. Les attributs et méthodes ont été renommés :

| Énoncé | Solution |
|---|---|
| `nom` | `nom_complet` |
| `salaire_base` | `remuneration_fixe` |
| `salaire_total()` | `calculer_remuneration()` |
| `prime` | `gratification` |
| `technologie` | `langage_maitrise` |
| `titre` | `intitule` |
| `annee` | `annee_parution` |
| `afficher()` | `presenter()` |
| `auteur` | `ecrivain` |
| `numero` | `edition` |
| `rechercher(titre)` | `chercher_par_titre(mot_cle)` |

## Structure du projet

```
.
├── README.md
├── exercice1_employes.py
├── exercice2_bibliotheque.py
└── test_exercices.py
```
