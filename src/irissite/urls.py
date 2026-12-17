from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api-auth/", include("rest_framework.urls")),  # API sayfasında giriş/çıkış linki
    path("", include("iris.urls")),
]
