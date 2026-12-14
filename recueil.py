"""Associer les numéros des figures aux panneaux et vérifier leur présence dans le PDF."""
from pathlib import Path
import fitz
import csv

groupes = [[529],[530],[532],[533,534],[536,537],[541,542,539,540],[544,545],[546,547,548],
           [550,551,552,553],[555,556],[558,559],[560,561,562],[564],[566],[567,568],[570],
           [1189],[1190,1191,1192],[1193,1194,1195],[1197,1198,1199],[1200,1201,1202],
           [1203,1204,1205],[1206,1207,1208],[1211],[1212,1213,1214],[1216,1217],[1218,1219],
           [1221,1222],[1224,1225,1226,1227],[1229,1230,1231,1232],[1234,1235,1236,1237],
           [1239,1240,1241,1242],[1244,1245,1246,1247],[1249,1250,1251,1252],[1253,1254,1255],
           [1257],[1259],[1260,1261]]
rapport = fitz.open('Oxia_Planum_Assaf_2026.pdf')
pages = {im['digest']:p.number+1 for p in rapport for im in p.get_image_info(hashes=True)}
recueil = fitz.open()
index, signets = [], []
for num, groupe in enumerate(groupes, 1):
    for k, ident in enumerate(groupe):
        cle = str(num) + ('abcd'[k] if len(groupe)>1 else '')
        chemin = Path(f'resultats/panneaux/{ident}.png')
        pix = fitz.Pixmap(str(chemin))
        if pix.alpha:
            pix = fitz.Pixmap(pix,0)
        source = pages[pix.digest]
        index.append([cle, source, len(index)+1, chemin.as_posix()])
        if not k:
            signets.append([1, f'Figure {num}', len(index)])
        page = recueil.new_page(width=842, height=595)
        page.insert_text((32,32), f'Oxia Planum    /    Figure {cle}', fontname='hebo', fontsize=14)
        page.insert_text((620,32), f'A. Assaf     /     Rapport français, page PDF {source}', fontsize=10)
        page.insert_image(fitz.Rect(26,48,816,572),filename=str(chemin))
assert len(index)==len(pages)==92
recueil.set_toc(signets)
recueil.set_metadata({'title':'Oxia Planum | Figures 1 à 38', 'author':'A. Assaf'})
recueil.save('Figures_Oxia.pdf',garbage=4,deflate=True)
with open('index_figures.csv','w',encoding='utf-8',newline='') as f:
    csv.writer(f).writerows([['figure','page_pdf','page_recueil','fichier']]+index)
