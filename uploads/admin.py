from django.contrib import admin
from .models import Document

@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ('original_name', 'size_bytes', 'mime_type', 'uploaded_at')
    search_fields = ('original_name', 'mime_type', 'sha256')
    readonly_fields = ('sha256', 'size_bytes', 'stored_path', 'uploaded_at')
