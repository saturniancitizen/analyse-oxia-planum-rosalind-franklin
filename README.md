# Oxia Planum · Contacts géologiques et mobilité de Rosalind Franklin

**A. Assaf · 14 décembre 2026**

[Rapport scientifique (PDF)](Oxia_Planum_Assaf_2026.pdf) · [Figures (PDF)](Figures_Oxia.pdf) · [Carnet exécuté](oxia_execute.ipynb) · [Code du carnet](oxia.ipynb) · [Données et sources](donnees/README.md)

Où le rover Rosalind Franklin pourrait-il approcher plusieurs unités géologiques en empruntant des pentes faibles à Oxia Planum ? Pour répondre à cette question, je croise les contacts cartographiés avec le relief issu du modèle numérique de terrain (MNT) CTX. Les images CTX et CaSSIS situent les secteurs dans leur contexte morphologique.

## Le secteur C3191-3513

Je retiens **C3191-3513**, à **18,0681° N et 335,7765° E** sur la sphère Mars 2000. Un contact de confiance élevée traverse la cellule centrale. Le secteur arrive en tête des [3 549 fenêtres admissibles](resultats/classement.csv) quand j’exige au moins trois directions d’approche. Depuis le nord-ouest, l’effort moteur maximal atteint **35 N** et le travail moteur environ **6 kJ** sur **307 m**.

![Localisation du secteur C3191-3513 sur les images orbitales et la carte géologique](resultats/localisation.png)

| Mesure ou calcul | Résultat |
|---|---|
| Centre sur la grille CTX, indices à partir de zéro | Ligne 3191, colonne 3513 |
| Coordonnées projetées | 19 354 m est, 1 070 981 m nord |
| [Emprise](resultats/secteur.shp) | 13 × 13 pixels, soit 69 200 m² projetés et environ 65 800 m² en métrique locale |
| [Répartition par surface](resultats/geologie_cible.csv) | lBu2 34,2 %, iDm 26,8 %, lBu1 23,1 %, rMm 16,0 % |
| [Pente du terrain](resultats/cellules.csv) | Moyenne et médiane de 1,2°, 95ᵉ centile de 2,2°, maximum de 2,5° |
| [Relief interne et rugosité](resultats/relief_cible.png) | Dénivelé de 5 m, écart quadratique moyen au plan local de 0,21 m sur des fenêtres de 5 × 5 pixels |
| [Profil nord-ouest](resultats/trajet.csv) | Montée cumulée de 0,49 m, descente cumulée de 1,43 m, pente absolue maximale de 0,64° |

Le profil descend globalement de 0,94 m. La gravité fournit environ 1,1 kJ sur les 7,1 kJ dissipés par le roulement. Le [bilan mécanique](resultats/bilan_cible.png) porte sur le travail longitudinal aux roues. La consommation électrique dépend aussi du rendement de la propulsion et des autres systèmes du rover.

## Sélection et limites

Je compare [83 403 centres situés sur des contacts](resultats/contacts_examines.csv.gz) dans la zone cartographiée. La fenêtre retenue se trouve dans le [contour fermé à un écart-type](resultats/LPC.shp) de fin de fenêtre de lancement (LPC) publié par Fawdon et al. (2024). Cette limite ne correspond ni à l’emprise complète de la mosaïque ni à un point d’atterrissage connu.

Le [protocole](selection.md) combine deux rangs de même poids. Le premier mesure la diversité géologique minimale pour neuf alignements de la carte. Le second compare les pentes maximales absolues de [huit profils](resultats/directions.csv) et retient la troisième plus faible. Neuf fenêtres forment le front de Pareto. Comme les fenêtres se chevauchent, je fournis aussi une [sélection de 84 secteurs disjoints](resultats/secteurs_distincts.csv).

C3191-3513 reste premier pour des poids géologiques de 25 %, 50 % et 75 %. Il se classe 5ᵉ, 6ᵉ et 12ᵉ pour des fenêtres de 9, 17 et 21 pixels de côté. Avec cinq directions exigées, il passe au 92ᵉ rang et C3175-3482 arrive en tête. Le [classement](resultats/sensibilite_classement.csv) dépend donc du nombre d’accès recherchés.

Le pas du MNT est d’environ 20 m. Sa [résolution effective](resultats/resolution_cible.csv) limite l’interprétation des petites variations d’altitude. Les profils comparent des approches locales à l’échelle orbitale. Les blocs, les propriétés du sol et les obstacles à l’échelle des roues demandent des observations complémentaires.

### Contrôles topographiques et mécaniques

- Le test des discontinuités signale 393 des 396 pixels de R24. J’écarte ce raccord probable de mosaïque. Le calcul de la rugosité en double précision ramène de 137 484 à 73 094 le nombre de pixels qui atteignent les deux seuils de pente et de rugosité. Le [tableau 3](resultats/tableau_3.csv) couvre 21 223 821 fenêtres complètes. La plus grande composante corrigée, [G3051](resultats/G3051.csv), compte 2 325 pixels, dont 1 715 en commun avec C1.
- Le scénario de référence utilise une masse de 310 kg et une pesanteur de 3,711 m/s². Je fixe le coefficient de roulement à 0,020, l’adhérence disponible à 0,40 et le plafond de propulsion à 300 N. Les [81 scénarios](resultats/scenarios_cible.csv) font varier les paramètres mécaniques.
- Un [dénivelé supplémentaire de 3 m](resultats/sensibilite_verticale.csv) sur le pas le plus exigeant porte l’effort à 157 N. Pour les hypothèses de dispersion de la pente et du roulement, le [contrôle de Monte-Carlo](resultats/dispersion_profil.csv) retrouve l’écart-type analytique de 11,6 N.

## Reproduire les calculs

Télécharger le dépôt complet ou le cloner. Si GitHub ne prévisualise pas le carnet, utiliser le bouton **Download raw file** sur sa page. Pour ouvrir les couches géographiques, conserver les fichiers associés à chaque fichier SHP et la [projection Mars 2000](resultats/Mars_2000.wkt).

Sous Linux 64 bits, prévoir Python 3.12, curl, environ 12 Go de mémoire vive et 10 Go de stockage libre. Depuis la racine du dépôt, lancer les commandes suivantes dans Bash. Vérifier les empreintes avant de régénérer les fichiers.

```bash
sha256sum -c CONTROLE.sha256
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

1. [versions.txt](versions.txt) fixe l’environnement complet. [requirements.txt](requirements.txt) indique les dépendances directes. Le [guide des données](donnees/README.md) décrit le téléchargement manuel des trois ZIP ORDO et la vérification des 44 fichiers sources.
2. [executer.py](executer.py) exécute les 42 cellules de code dans un noyau neuf. Il régénère le carnet exécuté et les [résultats](resultats/). Les premières cellules reproduisent notamment les calculs de contrôle sur C1 et R24. Les sections 33 à 37 traitent la sélection des contacts et les approches.
3. [verifier.py](verifier.py) compare les deux carnets, contrôle le recensement recalculé avec le CSV compressé, vérifie le classement et recalcule la géométrie, les fractions géologiques, le relief et le travail par segment. Le résultat attendu est C3191-3513, avec 3 549 fenêtres admissibles et neuf sur le front de Pareto.
4. [recueil.py](recueil.py) compare les [92 panneaux](resultats/panneaux/) aux images du rapport et régénère le recueil des 38 figures et son [index](index_figures.csv). Les graphiques hors du dossier des panneaux comprennent des analyses complémentaires, notamment celles de R2 et R33.

Deux exécutions dans des environnements virtuels distincts ont produit les mêmes 45 CSV, 108 PNG et 21 fichiers géographiques, octet pour octet. Sur une autre machine, le rendu graphique ou la date inscrite dans les fichiers DBF peuvent varier.

## Sources et licence

La comparaison s’appuie sur [Fawdon et al. (2021)](https://doi.org/10.1080/17445647.2021.1982035) pour la base orbitale et [Fawdon et al. (2024)](https://doi.org/10.1080/17445647.2024.2302361) pour la cartographie. Les objectifs scientifiques sont exposés par [Vago et al. (2017)](https://doi.org/10.1089/ast.2016.1533) et le contexte du site par [Quantin-Nataf et al. (2021)](https://doi.org/10.1089/ast.2019.2191). Les essais multirésolutions s’inscrivent dans les questions posées par [Kirk et al. (2020)](https://doi.org/10.5194/isprs-archives-XLIII-B3-2020-1129-2020) et [Turchinskaya et al. (2021)](https://www.hou.usra.edu/meetings/lpsc2021/pdf/2442.pdf). La [planification de trajet fondée sur le terrain](https://ieeexplore.ieee.org/document/9126145) fait également intervenir les blocs et les classes de franchissabilité. La présente comparaison porte sur le relief et les efforts longitudinaux.

La [licence du dépôt](LICENSE) couvre le code du projet. Les produits scientifiques conservent leurs conditions d’utilisation propres.

## Outils utilisés

Python, MATLAB, Jupyter, IPython, IPykernel, nbformat, NumPy, pandas, SciPy, Matplotlib, Rasterio, GDAL, GeoPandas, Shapely, GEOS, pyproj, PROJ, Pyogrio, Affine, Pillow, LaTeX, PyMuPDF, pypdf, Poppler, Git, GitHub, curl, ChatGPT
