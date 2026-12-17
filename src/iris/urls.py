from django.urls import include, path
from django.views.generic import RedirectView
from rest_framework.routers import DefaultRouter

from . import api, views

app_name = "iris"

# REST API (Bonus 1): router, ViewSet için tüm CRUD adreslerini otomatik üretir.
router = DefaultRouter()
router.register("samples", api.IrisSampleViewSet, basename="api-sample")
router.register("species", api.IrisSpeciesViewSet, basename="api-species")

urlpatterns = [
    path("", RedirectView.as_view(pattern_name="iris:sample_list", permanent=False), name="home"),

    # CRUD
    path("samples/", views.sample_list, name="sample_list"),
    path("samples/new/", views.sample_create, name="sample_create"),
    path("samples/<int:pk>/", views.sample_detail, name="sample_detail"),
    path("samples/<int:pk>/edit/", views.sample_update, name="sample_update"),
    path("samples/<int:pk>/delete/", views.sample_delete, name="sample_delete"),

    # Arama
    path("samples/search/", views.sample_search, name="sample_search"),

    # CSV
    path("csv/import/", views.csv_import, name="csv_import"),
    path("csv/export/", views.csv_export, name="csv_export"),

    # API
    path("api/", include(router.urls)),
]
