from django.shortcuts import render
from iris.models import IrisSample, IrisSpecies

def home(request):
    context = {
         "sample_count": IrisSample.objects.count(),
         "species_list": IrisSpecies.objects.all(),

    }
    return render(request, "home.html", context)