"""Streamlit Cloud entrypoint for the bundled menu-balance runtime."""
from pathlib import Path
import hashlib
import tempfile
import zipfile
import sys

archive=Path(__file__).with_name('runtime.zip')
digest=hashlib.sha256(archive.read_bytes()).hexdigest()
runtime=Path(tempfile.gettempdir())/('menu-balance-'+digest)
if not (runtime/'ui.py').exists():
    runtime.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(archive) as z:
        z.extractall(runtime)
if str(runtime) not in sys.path:
    sys.path.insert(0,str(runtime))
exec(compile((runtime/'ui.py').read_text(encoding='utf-8'),str(runtime/'ui.py'),'exec'))
