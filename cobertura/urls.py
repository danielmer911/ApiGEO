from django.urls import path
from .views import CoberturaView

urlpatterns = [
    path('cobertura/', CoberturaView.as_view(), name='cobertura'),
]
