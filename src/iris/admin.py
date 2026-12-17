from django.contrib import admin
from .models import IrisSpecies, IrisSample


@admin.register(IrisSpecies)
class IrisSpeciesAdmin(admin.ModelAdmin):
    list_display = ("name", "common_name", "native_region")
    search_fields = ("name", "common_name")


@admin.register(IrisSample)
class IrisSampleAdmin(admin.ModelAdmin):
    list_display = ("id", "sepal_length", "sepal_width", "petal_length", "petal_width", "species")
    list_filter = ("species",)