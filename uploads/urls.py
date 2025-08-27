from django.urls import path
from . import views

app_name = 'uploads'

urlpatterns = [
    path('', views.home_redirect, name='home'),
    path('upload/', views.upload_view, name='upload'),
    path('files/', views.list_view, name='list'),
    path('files/<uuid:pk>/download/', views.download_view, name='download'),
]
