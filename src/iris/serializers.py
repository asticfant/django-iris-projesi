from rest_framework import serializers

from .models import IrisSample, IrisSpecies


class IrisSpeciesSerializer(serializers.ModelSerializer):
    class Meta:
        model = IrisSpecies
        fields = ["id", "name", "common_name", "native_region", "bloom_season", "description", "image_path"]


class IrisSampleSerializer(serializers.ModelSerializer):
    # ForeignKey'i id yerine okunabilir tür adıyla ("Iris-setosa") göster ve kabul et.
    species = serializers.SlugRelatedField(slug_field="name", queryset=IrisSpecies.objects.all())

    class Meta:
        model = IrisSample
        fields = ["id", "sepal_length", "sepal_width", "petal_length", "petal_width", "species", "created_at"]
        read_only_fields = ["id", "created_at"]
