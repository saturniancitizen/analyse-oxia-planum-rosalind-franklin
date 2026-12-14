"""Télécharger les trois archives ORDO retenues et contrôler leur SHA-256."""
from pathlib import Path
from hashlib import file_digest
import sys, subprocess, tempfile

archives = (
    ('03_CTX.zip',30475302,'99995950d494eda33c3915c968e94cf2fd2fe1f58029bd931189676efee18171'),
    ('04_OPMap.zip',64671231,'df4db969ec5150ee80a98c96ba942b81c16daf68e84a347f9200f7203663c142'),
    ('02_a_CASSIS_georeferenced_sRGB_mosaic.zip',30475365,'15695563267940e5f40936d1ebd2ab79d93656f535ac2d91933965101cc6418a'),
)
def controler(p,attendu):
    with p.open('rb') as f:
        if file_digest(f,'sha256').hexdigest()!=attendu:
            raise ValueError(f'Empreinte incorrecte pour {p.name}')
def telecharger(dossier):
    dossier.mkdir(exist_ok=True,parents=True)
    for nom,ident,empreinte in archives:
        cible=dossier/nom
        if cible.exists():
            controler(cible,empreinte)
        else:
            with tempfile.TemporaryDirectory(dir=dossier) as tmp:
                fichier=Path(tmp)/nom
                subprocess.run(['curl','--fail','--silent','--show-error','--location','--retry','3','--proto','=https','--output',str(fichier),f'https://ndownloader.figshare.com/files/{ident}'],check=True)
                controler(fichier,empreinte)
                cible.hardlink_to(fichier)
        print(nom,'vérifié',flush=True)
if __name__=='__main__':
    telecharger(Path(sys.argv[1]).resolve())
