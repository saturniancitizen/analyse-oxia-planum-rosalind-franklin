"""Contrôle SHA-256 et extraction sélective de copies neuves. Python 3.12."""
from pathlib import Path
from hashlib import file_digest
import shutil,sys,zipfile,tempfile
D=Path(__file__).resolve().parent
source=Path(sys.argv[1]).resolve()
def verifier(path,sha):
    with path.open('rb') as f:
        if file_digest(f,'sha256').hexdigest()!=sha:
            raise ValueError(f'Empreinte différente pour {path.name}')
cass='02_a_CASSIS_georeferenced_sRGB_mosaic.zip'
with tempfile.TemporaryDirectory() as tmp:
    for name,sha in [('03_CTX.zip','99995950d494eda33c3915c968e94cf2fd2fe1f58029bd931189676efee18171'),('04_OPMap.zip','df4db969ec5150ee80a98c96ba942b81c16daf68e84a347f9200f7203663c142'),(cass,'15695563267940e5f40936d1ebd2ab79d93656f535ac2d91933965101cc6418a')]:
        path=source/name
        if name==cass and not path.exists():
            path=Path(tmp)/cass
            with path.open('xb') as out:
                for suffix in ('.001','.002'):
                    with (source/(cass+suffix)).open('rb') as part:
                        shutil.copyfileobj(part,out)
        verifier(path,sha)
        with zipfile.ZipFile(path) as arc:
            for item in arc.infolist():
                dest=D/item.filename
                if item.is_dir() or dest.resolve()==D or D not in dest.resolve().parents: continue
                if not (dest.name.startswith(('OP_02_','OP_04_','OP_05_','OP_07_','OP_08_')) or dest.name in ('UDL_HiRISE_DEM_1m_hs.tif','CTX_OXIA_DEM_20m.tif','CTX_OXIA_ORI_6m.tif','CASSIS_OP_sRGB_mosaic_4m_april2021.tif')): continue
                if dest.exists(): continue
                dest.parent.mkdir(exist_ok=True,parents=True)
                with arc.open(item) as f,dest.open('xb') as out:
                    shutil.copyfileobj(f,out)
        print(name,'vérifié')
for line in (D/'SHA256.txt').read_text().splitlines():
    sha,rel=line.split('  ',1)
    verifier(D/rel,sha)
print('Entrées vérifiées')
