from django import forms
from .validators import validate_pdf_size, validate_pdf_signature

class UploadForm(forms.Form):
    file = forms.FileField(
        label='Selecione um PDF',
        help_text='Apenas arquivos .pdf, até o limite definido.'
    )

    def clean_file(self):
        f = self.cleaned_data['file']
        validate_pdf_size(f)
        validate_pdf_signature(f)
        # content_type pode ser inconsistente; a assinatura é o principal
        return f
