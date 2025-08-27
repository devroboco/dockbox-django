from django.conf import settings
from django.contrib import messages
from django.core.files.storage import default_storage
from django.core.paginator import Paginator
from django.http import FileResponse, Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from .forms import UploadForm
from .models import Document
from .services import compute_sha256, save_to_storage

def home_redirect(request):
    return redirect('uploads:list')

def upload_view(request):
    if request.method == 'POST':
        form = UploadForm(request.POST, request.FILES)
        if form.is_valid():
            f = form.cleaned_data['file']
            sha256 = compute_sha256(f)
            stored_path = save_to_storage(f)

            Document.objects.create(
                original_name=f.name,
                stored_path=stored_path,
                mime_type='application/pdf',
                size_bytes=f.size,
                sha256=sha256,
            )
            messages.success(request, 'Upload realizado com sucesso.')
            return redirect(reverse('uploads:list'))
    else:
        form = UploadForm()
    return render(request, 'uploads/upload_form.html', {'form': form, 'max_mb': settings.MAX_UPLOAD_MB})

def list_view(request):
    qs = Document.objects.all()
    paginator = Paginator(qs, 10)
    page = request.GET.get('page')
    page_obj = paginator.get_page(page)
    return render(request, 'uploads/file_list.html', {'page_obj': page_obj})

def download_view(request, pk):
    doc = get_object_or_404(Document, pk=pk)
    if not default_storage.exists(doc.stored_path):
        raise Http404('Arquivo não encontrado no armazenamento.')
    f = default_storage.open(doc.stored_path, 'rb')
    resp = FileResponse(f, as_attachment=True, filename=doc.original_name)
    resp['Content-Type'] = 'application/pdf'
    return resp
