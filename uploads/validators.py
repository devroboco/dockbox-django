from django.conf import settings
from django.core.exceptions import ValidationError

def validate_pdf_size(file_obj):
    max_bytes = settings.MAX_UPLOAD_MB * 1024 * 1024
    if file_obj.size > max_bytes:
        raise ValidationError(f'Arquivo excede {settings.MAX_UPLOAD_MB} MB.')

def validate_pdf_signature(file_obj):
    # Verifica assinatura ASCII dos 4 primeiros bytes: %PDF
    pos = file_obj.tell()
    file_obj.seek(0)
    head = file_obj.read(4)
    file_obj.seek(pos)
    if head != b'%PDF':
        raise ValidationError('Arquivo não parece ser um PDF válido (assinatura %PDF ausente).')
