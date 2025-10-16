from django.urls import path
from . import views

urlpatterns = [
    path("", views.selector_view, name="selector"),
    
    path("api/municipios/<int:estado_id>/", views.municipios_por_estado, name="api_municipios"),
]
