import hashlib
import uuid
from datetime import datetime
from django.core.files.storage import default_storage
from django.utils.encoding import force_str

def compute_sha256(file_obj) -> str:
    """Calcula SHA-256 lendo o arquivo inteiro. Mantém o ponteiro original."""
    pos = file_obj.tell()
    file_obj.seek(0)
    h = hashlib.sha256()
    for chunk in iter(lambda: file_obj.read(8192), b''):
        h.update(chunk)
    file_obj.seek(pos)
    return h.hexdigest()

def build_storage_path() -> str:
    now = datetime.now()
    return f'uploads/{now:%Y}/{now:%m}/{uuid.uuid4().hex}.pdf'

def save_to_storage(file_obj) -> str:
    """Salva o arquivo no storage e retorna o caminho relativo (stored_path)."""
    stored_path = build_storage_path()
    pos = file_obj.tell()
    file_obj.seek(0)
    saved_path = default_storage.save(stored_path, file_obj)
    file_obj.seek(pos)
    return force_str(saved_path)
