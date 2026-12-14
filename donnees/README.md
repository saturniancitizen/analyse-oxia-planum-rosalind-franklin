# Produits sources et préparation

## Acquérir les trois archives

Le [script de téléchargement](telecharger.py) utilise les identifiants des fichiers ORDO hébergés par Figshare. Depuis la racine du dépôt, lancer les commandes suivantes avec Python 3.12 et curl.

```bash
python donnees/telecharger.py ../archives_oxia
python donnees/preparer.py ../archives_oxia
```

Pour un téléchargement manuel, enregistrer les trois ZIP dans le même dossier et exécuter la seconde commande. Les liens directs sont [CTX](https://ndownloader.figshare.com/files/30475302), [CaSSIS](https://ndownloader.figshare.com/files/30475365) et [carte géologique](https://ndownloader.figshare.com/files/64671231). Les trois fichiers totalisent environ 1,24 Go.
 Le script local vérifie leur empreinte SHA-256, extrait seulement les fichiers nécessaires et contrôle les 44 fichiers du [manifeste](SHA256.txt). Aucun identifiant de compte ni chemin personnel n’est requis.

| Archive de référence | Source et usage |
| --- | --- |
| 03_CTX.zip | [ORDO, CTX v1](https://doi.org/10.21954/ou.rd.16451220.v1). MNT CTX_OXIA_DEM_20m.tif et orthoimage CTX_OXIA_ORI_6m.tif de Mars Reconnaissance Orbiter. |
| 02_a_CASSIS_georeferenced_sRGB_mosaic.zip | [ORDO, CaSSIS v1](https://doi.org/10.21954/ou.rd.16451217.v1). Mosaïque CASSIS_OP_sRGB_mosaic_4m_april2021.tif du Trace Gas Orbiter. Le fichier complet ou les deux parties .001 et .002 sont acceptés. |
| 04_OPMap.zip | [Cartographie à haute résolution, ORDO v2](https://doi.org/10.21954/ou.rd.24147231.v2). Utiliser les couches ci-dessous et leurs fichiers compagnons. Les noms de version des couches ne désignent pas la version du dépôt ORDO. |

Le [paquet géographique ESA](https://archives.esac.esa.int/psa/ftp/Guest-Storage-Facility/ExoMars2022-RSOWG_Oxia-Planum_Geography-CaSSIS-CTX_V1.0/) et son [guide de 2022](https://archives.esac.esa.int/psa/ftp/Guest-Storage-Facility/ExoMars2022-RSOWG_Oxia-Planum_Geography-CaSSIS-CTX_V1.0/Product_User_Guide_ExoMars2022-RSOWG_Oxia-Planum_Geography-CaSSIS-CTX_V1.0.pdf) décrivent les observations CTX, les paires stéréo du tableau 5 et les fichiers du tableau 6. Le nom du paquet PSA est `ExoMars2022-RSOWG_Oxia-Planum_Geography-CaSSIS-CTX_V1.0`. Les répertoires de distribution peuvent différer de ceux des ZIP. La [grille kilométrique du lot 01_a](https://doi.org/10.21954/ou.rd.16451205.v1) sert au repérage dans la publication de 2021. Le calcul utilise directement les coordonnées métriques.

## Couches de la carte

- OP_08_GeoUnits_v3.shp fournit Unit_Code et Unit_Name. Les 17 enregistrements sont réparés en mémoire puis regroupés en 15 codes. Le raster OP_10_GeoUnits_v4_1m ne remplace pas les polygones.
- OP_02_EllipsesLines_v2.shp conserve Sigma et LaunchOpp. Seule la ligne fermée est convertie en polygone pour la mesure surfacique.
- OP_05_LinearFeatures_v2.shp et OP_04_Contours_5m_v2.shp apportent les traits et les courbes. Le champ TYPE est conservé dans la langue de la source.
- OP_07_GeoContacts_v2.shp permet de mesurer la distance aux contacts et de lire le degré de confiance cartographique.
- UDL_HiRISE_DEM_1m_hs.tif est un ombrage. Il ne fournit pas les altitudes du modèle HiRISE.

## Vérifier et extraire

Depuis la racine du projet, lancer `python donnees/preparer.py /chemin/vers/archives`. La reconstruction des deux parties se fait dans un répertoire temporaire. Le programme ne remplace aucun produit existant. Une différence d’empreinte interrompt la préparation. En cas de réédition d’une archive, comparer les fichiers extraits dans un dossier distinct au manifeste avant de la considérer comme équivalente. Les empreintes identifient les copies analysées, sans certification de l’éditeur.

La projection équirectangulaire Mars 2000 utilise un rayon équatorial de 3 396 190 m, un méridien central de 335,45° E et un parallèle standard de 0°. Le MNT est une grille de 5 935 × 6 018 cellules de 20,234118 m. Le lecteur convertit les valeurs absentes du MNT en NaN et respecte la valeur nulle de l’orthoimage. Pour CaSSIS, les triplets noirs sont exclus du décompte des centres avec signal. Les contrastes d’affichage sont étirés entre les centiles 1 et 99 par fenêtre. Les statistiques ne sont pas mesurées sur ces rendus.

## Crédits

Fawdon, Grindrod, Orgel et al., [The geography of Oxia Planum](https://doi.org/10.1080/17445647.2021.1982035). Fawdon, Orgel, Adeli et al., [The high-resolution map of Oxia Planum](https://doi.org/10.1080/17445647.2024.2302361). Remerciements aux équipes MRO/CTX, MRO/HiRISE et TGO/CaSSIS, à l’ESA et à The Open University. Les figures sont des extraits, superpositions et calculs dérivés. Les licences et mentions d’attribution des notices d’origine restent applicables.

## Géoréférencement de C3191-3513

Pour superposer les couches, conserver leur projection d’origine. Ouvrir ensemble le raster CTX et les fichiers secteur.shp, centre.shp, approche.shp et LPC.shp du dossier resultats. Les fichiers .shx, .dbf, .cpg et .prj de même nom doivent rester à côté du .shp. [Mars_2000.wkt](../resultats/Mars_2000.wkt) reprend le système du MNT. Éviter toute attribution WGS 84 terrestre.

Le centre du pixel de ligne 3191 et de colonne 3513 en base zéro se situe à 19 354,024 m est et 1 070 980,811 m nord. Les indices inclus vont de 3185 à 3197 et de 3507 à 3519. Les bords du carré sont à 19 222,50 et 19 485,55 m en est, 1 070 849,29 et 1 071 112,33 m en nord. La distance minimale au contour LPC est de 127 m projetés. L’ellipse est celle de la version distribuée de la carte. Les trois polylignes ouvertes sont conservées comme lignes.

La [section 2.1 de Fawdon et al. (2024)](https://oro.open.ac.uk/97016/1/97016.pdf) décrit la sphère Mars 2000. Les paramètres du raster donnent une latitude de référence de 0° et une longitude centrale de 335,45° E. En prenant R = 3 396 190 m, la latitude vaut y/R et la différence de longitude x/R en radians. Cette convention donne **18,068094° N et 335,776514° E**. L’étendue nord-sud de la grille complète correspond à 17,103–19,158° N, en accord avec l’emprise régionale de la publication à l’arrondi et au découpage près.

Le WKT contient aussi un ellipsoïde d’aplatissement inverse 169,894447. Avec [PROJ 9.8.1](https://proj.org/en/stable/operations/projections/eqc.html), son inversion ellipsoïdale donne 18,271989° N. Cette valeur figure dans lat_proj_N pour contrôler la transformation. Pour reproduire la localisation de l’étude, utiliser **lat_sph_N**, lon_E et surtout les coordonnées projetées. La différence de convention n’est pas une incertitude mesurée du relief.

Les trois archives suffisent aux calculs. Les [modèles stéréo complémentaires du Planetary Surfaces Group](https://www.planetsurf.space/resources) comprennent un [ensemble de neuf MNT HiRISE](https://doi.org/10.6084/m9.figshare.17014424). Aucune altitude de cet ensemble n’intervient dans les résultats. L’ombrage fourni avec la carte sert au contrôle visuel.

## Paramètres physiques et méthodes

- [ESA, rover Rosalind Franklin](https://www.esa.int/missions/about-us/directorates/human-and-robotic-exploration/mars/exomars/rosalind-franklin-rover) pour les 310 kg et les six roues. [Moving on Mars](https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Exploration/ExoMars/Moving_on_Mars) pour le rythme de référence de 100 m par sol. La répartition sur 218 sols est un exemple de calendrier.
- [Manuel ESA de sélection du site, p. 11](https://sci.esa.int/documents/33431/35950/1567258130694-ExoMars_LSS_User_Manual_V1_17Dec13.pdf) et [étude MarsFAST](https://sci.esa.int/documents/34923/36148/1567260221093-MarsFast_CDF_study_report.pdf). Les diamètres de 285 et 250 mm décrivent des conceptions documentées. Le calcul longitudinal ne dépend pas du diamètre.
- [NASA JSC, présentation de 2015, p. 12](https://ntrs.nasa.gov/citations/20160007377) pour la gravité de 3,711 m/s². [JPL, paramètres planétaires](https://ssd.jpl.nasa.gov/planets/phys_par.html) pour la comparaison sphérique. Les valeurs d’adhérence, de résistance au roulement et de force motrice sont des hypothèses de calcul.
