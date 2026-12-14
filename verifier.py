"""Contrôles croisés à partir du MNT natif et des fichiers du carnet. Lancer depuis la racine."""
from pathlib import Path
import numpy as np
import pandas as pd
import rasterio as rio
import geopandas as gp
import shapely as sh
import nbformat
from scipy.optimize import brentq
from math import radians, sin, cos, degrees, log
from rasterio.windows import Window
from pyproj import Transformer
from itertools import product
out=Path('resultats')
def lire(n):
    return pd.read_csv(out/(n+'.csv'),float_precision='round_trip')
def proche(a,b,tol=1e-6):
    np.testing.assert_allclose(a,b,rtol=0,atol=tol)
for nom in ['oxia','oxia_execute']:
    nb=nbformat.read(nom+'.ipynb',4)
    nbformat.validate(nb)
    cellules=[c for c in nb.cells if c.cell_type=='code']
    if nom=='oxia':
        code=[c.source for c in cellules]
    else:
        assert code==[c.source for c in cellules]
        assert [c.execution_count for c in cellules]==list(range(1,43))
        assert not any(o.output_type=='error' for c in cellules for o in c.outputs)
import gzip
from hashlib import file_digest
archive=out/'contacts_examines.csv.gz'
calcul=out/'contacts_examines.csv'
if calcul.exists():
    with gzip.open(archive,'rb') as a, calcul.open('rb') as b:
        assert file_digest(a,'sha256').digest()==file_digest(b,'sha256').digest()
    cat=lire('contacts_examines')
else:
    cat=pd.read_csv(archive,float_precision='round_trip')
pics=cat[['pic_'+x for x in ['N','NE','E','SE','S','SO','O','NO']]].fillna(999).to_numpy()
cat['acces']=np.partition(pics,2,axis=1)[:,2]
poids=310*3.711
limite=degrees(brentq(lambda t:poids*(sin(t)+.02*cos(t))-300,0,1))
ad=cat[cat[['valide','carte','LPC','confiance']].all(axis=1)&(cat.substratum>=.1)&(cat.seconde>=.1)&(cat.acces<=limite)].copy()
rang=lire('classement').set_index('site')
assert set(ad.site)==set(rang.index) and len(ad)==len(rang)==3549
# Les égalités se traitent sur les valeurs binaires de l'export.
for w in [25,50,75]:
    score=(w*ad.H_min.rank(pct=True)+(100-w)*ad.acces.rank(ascending=False,pct=True))/100
    proche(score,rang.loc[ad.site,'score'+str(w)])
    assert ad.loc[score.idxmax(),'site']==rang.index[0]
for l in rang.itertuples():
    dom=(rang.H_min>=l.H_min)&(rang.acces_deg<=l.acces_deg)&((rang.H_min>l.H_min)|(rang.acces_deg<l.acces_deg))
    assert bool(l.pareto)==(not dom.any())
v=rang.iloc[0]
i,j=int(v.ligne),int(v.colonne)
with rio.open(next(Path('donnees').rglob('CTX_OXIA_DEM_20m.tif'))) as src:
    z=src.read(1,window=Window(j-8,i-8,17,17),masked=True).astype(float)
    assert z.count()==17**2
    z=z.data
    x,y=src.xy(i,j)
    h,k=src.res
    proche([x,y],[v.x_m,v.y_m])
    # Inversion sphérique explicite, distincte de la conversion ellipsoïdale du WKT.
    inv=Transformer.from_pipeline('+proj=pipeline +step +inv +proj=eqc +R=3396190 +lon_0=335.45 +lat_ts=0 +step +proj=unitconvert +xy_in=rad +xy_out=deg')
    lon,lat=inv.transform(x,y)
    proche([lon%360,lat],[v.lon_E,v.lat_sph_N])
    pt=np.array([src.xy(i+u,j+t) for u,t in product(range(-6,7),repeat=2)])
    corps=gp.read_file(out/'secteur.shp').geometry.iloc[0]
    ellipse=gp.read_file(out/'LPC.shp').geometry.iloc[0]
    route=gp.read_file(out/'approche.shp').geometry.iloc[0]
    assert ellipse.covers(corps) and ellipse.covers(route)
    assert sh.contains_xy(corps,*pt.T).all()
    proche(corps.area,h*k*169)
    alt=np.array(list(src.sample(route.coords))).astype(float).ravel()
    ztot=src.read(1,masked=True)
    assert ztot.count()==21274732
    assert (src.width,src.height)==(5935,6018)
uv=np.array(list(product(range(-2,3),repeat=2)))
design=np.c_[np.ones(25),uv]
pentes=[];residus=[]
for u,t in product(range(2,15),repeat=2):
    dx=h*cos((y-(u-8)*k)/3396190)
    pente=degrees(np.arctan(np.hypot((z[u,t+1]-z[u,t-1])/(2*dx),(z[u+1,t]-z[u-1,t])/(2*k))))
    pentes.append(pente)
    obs=z[u-2:u+3,t-2:t+3].ravel()
    ajust=design@np.linalg.lstsq(design,obs,rcond=None)[0]
    residus.append(np.linalg.norm(obs-ajust)/5)
cell=lire('cellules')
proche(pentes,cell.angle_deg)
proche(residus,cell.rms_m,1e-5)
proche(np.mean(pentes),v.pente_deg_moy)
proche(np.ptp(z[2:-2,2:-2]),v.relief_m)
proche(-sum(f*log(f) for f in cell.code.value_counts(normalize=True)),v.H)
unites=gp.read_file(next(Path('donnees').rglob('OP_08_GeoUnits_v3.shp')))
# Contrôle indépendant par découpage local des unités réparées en utilisant le réseau de lignes.
fractions={}
for codeg,grp in unites.groupby('Unit_Code'):
    parts=[sh.make_valid(obj).intersection(corps) for obj in grp.geometry if sh.box(*obj.bounds).intersects(corps)]
    if parts and sh.union_all(parts).area>0:
        fractions[codeg]=100*sh.union_all(parts).area/corps.area
geo=lire('geologie_cible').set_index('Unit_Code')
assert set(geo.index)==set(fractions)
for codeg,pct in fractions.items():proche(pct,geo.loc[codeg,'pct'])
proche(geo.pct.sum(),100)
t=lire('trajet')
proche(alt,np.r_[t.z0.iloc[0],t.z1])
distance=np.hypot((t.x1-t.x0)*np.cos((t.y1+t.y0)/6792380),t.y1-t.y0)
proche(distance,t.dx_m)
proche(np.degrees(np.arctan(np.diff(alt)/distance)),t.angle_deg)
proche(poids*(np.diff(alt)+.02*distance),t.travail_J)
proche(t.demande*t.ds_m,t.travail_J)
proche(t.mu_requis,t.demande/t.normale)
proche(t.travail_J.sum(),poids*(alt[-1]-alt[0]+.02*distance.sum()))
for s in lire('scenarios_cible').itertuples():
    effort=3.711*s.m*(np.diff(alt)+s.Crr*distance)/np.hypot(distance,np.diff(alt))
    proche(effort.max(),s.pic_N)
    proche(np.maximum(0,effort*t.ds_m).sum(),s.moteur_J)
    assert (effort>s.F).sum()==0
print(rang.index[0],len(ad),'fenêtres admises,',int(rang.pareto.sum()),'sur le front de Pareto.')
print('Contrôles du classement, des coordonnées, de la géologie, du relief et du travail réussis.')
