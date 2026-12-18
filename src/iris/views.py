import csv
import io

from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.db import transaction
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CSVImportForm, IrisSampleForm, SampleSearchForm
from .models import IrisSample, IrisSpecies


# ---------------------------------------------------------------------------
# CRUD (Kriter 3) - her işlem için ayrı sayfa
# ---------------------------------------------------------------------------

@login_required
def sample_list(request):
    samples = IrisSample.objects.select_related("species").all()
    return render(request, "iris/sample_list.html", {"samples": samples})


@login_required
def sample_detail(request, pk):
    sample = get_object_or_404(IrisSample.objects.select_related("species"), pk=pk)
    return render(request, "iris/sample_detail.html", {"sample": sample})


@login_required
@permission_required("iris.add_irissample", raise_exception=True)
def sample_create(request):
    if request.method == "POST":
        form = IrisSampleForm(request.POST)
        if form.is_valid():
            sample = form.save()
            messages.success(request, f"Örnek #{sample.pk} eklendi.")
            return redirect("iris:sample_detail", pk=sample.pk)
    else:
        form = IrisSampleForm()
    return render(request, "iris/sample_form.html", {"form": form, "title": "Yeni Örnek Ekle"})

@login_required
@permission_required("iris.change_irissample", raise_exception=True)
def sample_update(request, pk):
    sample = get_object_or_404(IrisSample, pk=pk)
    if request.method == "POST":
        form = IrisSampleForm(request.POST, instance=sample)
        if form.is_valid():
            form.save()
            messages.success(request, f"Örnek #{sample.pk} güncellendi.")
            return redirect("iris:sample_detail", pk=sample.pk)
    else:
        form = IrisSampleForm(instance=sample)
    return render(request, "iris/sample_form.html",
                  {"form": form, "title": f"Örnek #{sample.pk} Düzenle", "sample": sample})

@login_required
@permission_required("iris.delete_irissample", raise_exception=True)
def sample_delete(request, pk):
    sample = get_object_or_404(IrisSample, pk=pk)
    if request.method == "POST":
        sample_id = sample.pk
        sample.delete()
        messages.success(request, f"Örnek #{sample_id} silindi.")
        return redirect("iris:sample_list")
    return render(request, "iris/sample_confirm_delete.html", {"sample": sample})


# ---------------------------------------------------------------------------
# Arama (Kriter 7) - eklentisiz, en az 3 alan, AND mantığı
# ---------------------------------------------------------------------------

# Form alanı -> veritabanı sorgusu eşlemesi
SEARCH_FILTERS = {
    "species": "species",
    "sepal_length_min": "sepal_length__gte",
    "sepal_length_max": "sepal_length__lte",
    "petal_length_min": "petal_length__gte",
    "petal_length_max": "petal_length__lte",
    "petal_width_min": "petal_width__gte",
    "petal_width_max": "petal_width__lte",
}

@login_required
def sample_search(request):
    form = SampleSearchForm(request.GET or None)
    results = None

    if form.is_bound and form.is_valid():
        results = IrisSample.objects.select_related("species").all()
        # Her dolu alan için .filter() zincirine bir koşul eklenir.
        # Art arda .filter() çağrıları AND anlamına gelir.
        for field_name, lookup in SEARCH_FILTERS.items():
            value = form.cleaned_data.get(field_name)
            if value is not None:
                results = results.filter(**{lookup: value})

    return render(request, "iris/sample_search.html", {"form": form, "results": results})


# ---------------------------------------------------------------------------
# CSV İçe / Dışa Aktarma (Kriter 8) - eklentisiz, Python'un csv modülü ile
# ---------------------------------------------------------------------------

CSV_HEADER = ["sepal_length", "sepal_width", "petal_length", "petal_width", "species"]

@login_required
def csv_export(request):
    response = HttpResponse(content_type="text/csv; charset=utf-8")
    response["Content-Disposition"] = 'attachment; filename="iris_export.csv"'

    writer = csv.writer(response)
    writer.writerow(CSV_HEADER)
    for s in IrisSample.objects.select_related("species").all():
        writer.writerow([s.sepal_length, s.sepal_width, s.petal_length, s.petal_width, s.species.name])
    return response


def _is_number(text):
    try:
        float(text)
        return True
    except ValueError:
        return False

@login_required
@permission_required("iris.add_irissample", raise_exception=True)
def csv_import(request):
    if request.method == "POST":
        form = CSVImportForm(request.POST, request.FILES)
        if form.is_valid():
            uploaded = form.cleaned_data["csv_file"]
            try:
                text = uploaded.read().decode("utf-8-sig")
            except UnicodeDecodeError:
                messages.error(request, "Dosya UTF-8 formatında okunamadı.")
                return redirect("iris:csv_import")

            new_samples = []
            errors = []
            species_cache = {sp.name: sp for sp in IrisSpecies.objects.all()}

            for line_no, row in enumerate(csv.reader(io.StringIO(text)), start=1):
                row = [cell.strip() for cell in row]
                if not row or all(cell == "" for cell in row):
                    continue  # boş satırları atla (UCI dosyasının sonundaki gibi)
                if line_no == 1 and not _is_number(row[0]):
                    continue  # başlık satırı varsa atla
                if len(row) < 5:
                    errors.append(f"Satır {line_no}: 5 sütun bekleniyordu.")
                    continue
                try:
                    values = [float(v) for v in row[:4]]
                except ValueError:
                    errors.append(f"Satır {line_no}: ölçümler sayı olmalı.")
                    continue

                species_name = row[4]
                species = species_cache.get(species_name)
                if species is None:
                    # Bilinmeyen tür adı gelirse türü otomatik oluştur.
                    species = IrisSpecies.objects.create(name=species_name, common_name=species_name)
                    species_cache[species_name] = species

                new_samples.append(IrisSample(
                    sepal_length=values[0], sepal_width=values[1],
                    petal_length=values[2], petal_width=values[3],
                    species=species,
                ))

            # Hepsi ya da hiçbiri: hata olursa veritabanı yarım kalmaz.
            with transaction.atomic():
                if form.cleaned_data["replace_existing"]:
                    IrisSample.objects.all().delete()
                IrisSample.objects.bulk_create(new_samples)

            messages.success(request, f"{len(new_samples)} örnek içe aktarıldı.")
            for err in errors[:10]:
                messages.warning(request, err)
            return redirect("iris:sample_list")
    else:
        form = CSVImportForm()

    return render(request, "iris/csv_import.html",
                  {"form": form, "sample_count": IrisSample.objects.count()})
