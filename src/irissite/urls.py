from django.contrib import admin
from django.urls import include, path
from .views import home  # Anasayfa görünümünü içe aktar
   


urlpatterns = [
    path("admin/", admin.site.urls),
    path("api-auth/", include("rest_framework.urls")),  # API sayfasında giriş/çıkış linki
    path("accounts/", include("accounts.urls")),  # accounts uygulamasının URL'lerini dahil et
    path("", home , name="home"),  # Anasayfa URL'si
    path("", include("iris.urls")), 
    path("ml/", include("ml.urls")),

]
