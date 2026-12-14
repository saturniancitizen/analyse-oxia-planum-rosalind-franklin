# Oxia Planum · Géologie et mobilité de Rosalind Franklin

**A. Assaf · Révision du 14 décembre 2026**

Quels contacts géologiques peut-on approcher par des pentes faibles dans le secteur cartographié d’Oxia Planum ?

[Rapport en français](Oxia_Planum_Assaf_2026.pdf) · [Carnet exécuté](oxia_execute.ipynb) · [Carte de localisation](resultats/localisation.png) · [Relief](resultats/relief_cible.png) · [Bilan mécanique](resultats/bilan_cible.png) · [Données](donnees/README.md)

## Résultat principal

Je retiens **C3191-3513**, au premier rang des 3 549 fenêtres admissibles avec trois directions d’approche. Son centre se trouve à **18,0681° N et 335,7765° E**, dans le contour fermé à un écart-type correspondant à la fin de la fenêtre de lancement (LPC) représentée par Fawdon et al. (2024). Cette fenêtre de 13 × 13 pixels couvre quatre unités géologiques. Les deux unités du substratum inférieur occupent ensemble 57,3 % de la surface. Le secteur aurait échappé à une recherche limitée aux terrains à la fois pentus et rugueux.

Un contact géologique classé comme fiable traverse la cellule centrale. Depuis le nord-ouest, l’effort moteur maximal atteint **35 N** pour un travail mécanique d’environ **6 kJ** dans le scénario de référence. Sur cette coupe de 307 m, la pente absolue ne dépasse pas 0,64°. Dans le scénario de référence, le roulement demande davantage de travail que la variation d’altitude. Le poids facilite la progression car l’arrivée est plus basse que le départ.

| Grandeur | Valeur |
|---|---|
| Centre projeté, Mars 2000 | 19 354,02 m est et 1 070 980,81 m nord |
| Coordonnées sphériques | 18,0681° N et 335,7765° E |
| Emprise sur la grille | Environ 69 200 m² projetés et 65 800 m² avec la métrique locale |
| Pente moyenne, médiane, 95e centile et maximum | 1,2°, 1,2°, 2,2° et 2,5° |
| Rugosité moyenne et relief interne | 0,21 m sur une fenêtre de 5 × 5 pixels et 5,0 m de relief |
| Fractions surfaciques par intersection | lBu2 34,2 %, iDm 26,8 %, lBu1 23,1 %, rMm 16,0 % |
| Distance horizontale et longueur sur le profil | Environ 307 m dans les deux cas |
| Montée et descente cumulées | 0,49 m et 1,43 m |
| Travail moteur et effort maximal le long du profil | Environ 6 kJ et 35 N |

Le [profil](resultats/trajet.csv) part d’un point de comparaison local. Le point d’atterrissage et le trajet réel du rover restent à déterminer. Les coordonnées identifient des centres de grille. Leurs décimales permettent de reproduire les calculs.

## Choix du secteur

Le [protocole de sélection](selection.md) sépare la recherche des reliefs difficiles de celle des contacts accessibles. Parmi 83 403 centres de contact examinés, 3 549 satisfont les critères. Les fenêtres voisines se recouvrent. Le [classement complet](resultats/classement.csv) comprend neuf centres sur le front de Pareto. Une sélection successive sans recouvrement conserve [84 fenêtres](resultats/secteurs_distincts.csv). La première autre fenêtre, C3082-3348, présente une diversité minimale légèrement plus faible et une troisième pente maximale légèrement plus forte.

C3191-3513 arrive en tête avec des poids géologiques de 25 %, 50 % et 75 %. Avec des fenêtres de 9, 17 et 21 pixels de côté, le même centre se classe respectivement 5e, 6e et 12e. Avec cinq directions exigées au lieu de trois, C3191-3513 passe au 92e rang et C3175-3482 arrive en tête. C3191-3513 est donc un secteur de référence pour la comparaison, sans optimum unique à toutes les échelles.

- [Ensemble des contacts examinés](resultats/contacts_examines.csv.gz) et [variantes de classement](resultats/sensibilite_classement.csv)
- [Centres du secteur](resultats/cellules.csv), [unités par surface](resultats/geologie_cible.csv) et [résolution](resultats/resolution_cible.csv)
- [Huit directions](resultats/directions.csv), [forces](resultats/forces_cible.csv), [81 scénarios](resultats/scenarios_cible.csv), [erreurs différentielles](resultats/bornes_profil.csv) et [quantiles conditionnels](resultats/dispersion_profil.csv)
- [Polygone](resultats/secteur.shp), [centre](resultats/centre.shp), [tracé](resultats/approche.shp) et [LPC](resultats/LPC.shp). Conserver les fichiers compagnons lors du téléchargement.

## Contrôles du relief

Le test des discontinuités signale 393 des 396 pixels de R24. Je l’écarte de la sélection en raison d’un raccord probable de la mosaïque. Pour la classification régionale, le calcul en double précision réduit de 137 484 à 73 094 le nombre de pixels qui atteignent les deux seuils. Les [quatre classes du tableau 3](resultats/tableau_3.csv) couvrent 21 223 821 fenêtres complètes. La plus grande composante corrigée, [G3051](resultats/G3051.csv), compte 2 325 pixels, dont 1 715 appartenaient à C1. Les premières sections du carnet reproduisent le calcul initial pour mesurer cet écart.

Les [perturbations du dénivelé](resultats/sensibilite_verticale.csv) évaluent la sensibilité du profil à l’altitude. Un ajout de 3 m au dénivelé du pas le plus exigeant porte l’effort à 157 N. Le contrôle de Monte-Carlo sur la pente et le roulement retrouve l’écart-type analytique de 11,6 N.

## Exécution

L’environnement de référence est Linux 64 bits, Python 3.12. Le [guide des données](donnees/README.md) décrit les trois archives. Le téléchargement automatique utilise curl. Si les archives sont déjà disponibles, passer directement à la préparation. Les fichiers volumineux restent hors du dépôt. Prévoir environ 12 Go de mémoire vive et 10 Go de stockage libre.

Depuis la racine du projet, dans un terminal Bash, exécuter les commandes suivantes.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r versions.txt
python -m pip check
python donnees/telecharger.py ../archives_oxia
python donnees/preparer.py ../archives_oxia
python -Xfrozen_modules=off executer.py
python verifier.py
python recueil.py
```

[versions.txt](versions.txt) fixe l’environnement complet. [requirements.txt](requirements.txt) donne les dépendances directes. Le [lanceur](executer.py) exécute les 42 cellules de code du [carnet source](oxia.ipynb) dans un noyau neuf. Les résultats et le carnet exécuté sont régénérés à chaque passage. Le [contrôle croisé](verifier.py) relit notamment le MNT, ajuste les plans locaux par moindres carrés, vérifie le classement et recalcule le travail par segment. Le [recueil](Figures_Oxia.pdf) et son [index](index_figures.csv) sont régénérés après comparaison des 92 panneaux avec les images du rapport.

Le fichier `contacts_examines.csv.gz` contient les 83 403 lignes du recensement. Le carnet régénère le CSV décompressé. Le contrôle croisé vérifie son identité avec la copie distribuée.

Les sections 1 à 17 du carnet décrivent le relief, C1 et les régions initiales. Les sections 18 à 26 traitent le masque bidirectionnel, R2, R33 et les translations. Les sections 27 à 32 couvrent la recherche régionale, le tableau 3 corrigé et les figures topographiques. Les sections 33 à 37 calculent les fenêtres de contact et les approches. Les sections 38 à 42 traitent la dynamique de comparaison sur R2 et les figures mécaniques et géographiques. Les PNG numérotés de [panneaux](resultats/panneaux/) font foi pour le rapport. Les fichiers figure38a.png et figure38b.png, hors de ce dossier, sont des analyses complémentaires de R2 et R33.

Deux exécutions dans des environnements virtuels distincts donnent des fichiers identiques pour les 45 CSV, 108 PNG et 21 fichiers géographiques. Pour contrôler l’intégrité des fichiers distribués avant de les régénérer sous Linux, lancer `sha256sum -c CONTROLE.sha256`. Le rendu graphique et les dates dans les tables DBF peuvent varier entre systèmes ou dates d’exécution.

## Portée scientifique

Le MNT décrit le relief à plusieurs dizaines de mètres. Les panneaux de l’[imagerie locale](resultats/localisation.png) situent les contacts, sans résoudre les obstacles à l’échelle des roues. Les lignes de la carte portent des niveaux de confiance différents. L’effort calculé dépend de la direction choisie. Le scénario mécanique emploie 310 kg et 3,711 m/s² avec un coefficient de roulement de 0,020, une adhérence disponible de 0,40 et un plafond de propulsion de 300 N. Le travail mécanique n’inclut pas les pertes électriques.

La comparaison s’appuie sur [Fawdon et al. (2021)](https://doi.org/10.1080/17445647.2021.1982035) pour la base orbitale et [Fawdon et al. (2024)](https://doi.org/10.1080/17445647.2024.2302361) pour la cartographie. Les objectifs scientifiques sont exposés par [Vago et al. (2017)](https://doi.org/10.1089/ast.2016.1533) et le contexte du site par [Quantin-Nataf et al. (2021)](https://doi.org/10.1089/ast.2019.2191). Les essais multirésolutions s’inscrivent dans les questions posées par [Kirk et al. (2020)](https://doi.org/10.5194/isprs-archives-XLIII-B3-2020-1129-2020) et [Turchinskaya et al. (2021)](https://www.hou.usra.edu/meetings/lpsc2021/pdf/2442.pdf). La [planification de trajet fondée sur le terrain](https://ieeexplore.ieee.org/document/9126145) fait également intervenir les blocs et les classes de franchissabilité. La présente comparaison porte sur le relief et les efforts longitudinaux.

La [licence du dépôt](LICENSE) couvre le code du projet. Les produits scientifiques conservent leurs conditions d’utilisation propres.

## Versions antérieures

Les [documents antérieurs](archives/) conservent le rapport, les figures, le carnet et le simulateur publiés avant cette révision. Le simulateur reprend l’ancienne sélection. Pour reproduire les résultats de C3191-3513, utiliser le carnet et les scripts à la racine du dépôt.

## Outils utilisés

Python, MATLAB, Jupyter, IPython, IPykernel, nbformat, NumPy, pandas, SciPy, Matplotlib, Rasterio, GDAL, GeoPandas, Shapely, GEOS, pyproj, PROJ, Pyogrio, Affine, Pillow, LaTeX, PyMuPDF, pypdf, Poppler, Git, GitHub, curl, ChatGPT
