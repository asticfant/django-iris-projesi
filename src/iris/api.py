from rest_framework import viewsets

from .models import IrisSample, IrisSpecies
from .serializers import IrisSampleSerializer, IrisSpeciesSerializer


class IrisSampleViewSet(viewsets.ModelViewSet):
    """Ana model için tam CRUD API: list, retrieve, create, update, partial_update, destroy."""

    queryset = IrisSample.objects.select_related("species").all()
    serializer_class = IrisSampleSerializer


class IrisSpeciesViewSet(viewsets.ReadOnlyModelViewSet):
    """Türler sadece okunabilir (örnek eklerken hangi türlerin olduğunu görmek için)."""

    queryset = IrisSpecies.objects.all()
    serializer_class = IrisSpeciesSerializer
