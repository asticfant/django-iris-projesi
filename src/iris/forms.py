from django import forms
from .models import IrisSample, IrisSpecies


class IrisSampleForm(forms.ModelForm):
    class Meta:
        model = IrisSample
        fields = ["sepal_length", "sepal_width", "petal_length", "petal_width", "species"]
        labels = {
            "sepal_length": "Sepal Uzunluk (cm)",
            "sepal_width": "Sepal Genişlik (cm)",
            "petal_length": "Petal Uzunluk (cm)",
            "petal_width": "Petal Genişlik (cm)",
            "species": "Tür",
        }
        widgets = {
            "sepal_length": forms.NumberInput(attrs={"step": "0.1", "min": "0"}),
            "sepal_width": forms.NumberInput(attrs={"step": "0.1", "min": "0"}),
            "petal_length": forms.NumberInput(attrs={"step": "0.1", "min": "0"}),
            "petal_width": forms.NumberInput(attrs={"step": "0.1", "min": "0"}),
        }

class SampleSearchForm(forms.Form):
    """Arama formu: doldurulan tüm kriterler AND mantığıyla birleştirilir."""

    species = forms.ModelChoiceField(
        queryset=IrisSpecies.objects.all(),
        required=False,
        empty_label="Tüm türler",
        label="Tür",
    )
    sepal_length_min = forms.FloatField(required=False, min_value=0, label="Sepal uzunluk (en az)",
                                        widget=forms.NumberInput(attrs={"step": "0.1"}))
    sepal_length_max = forms.FloatField(required=False, min_value=0, label="Sepal uzunluk (en çok)",
                                        widget=forms.NumberInput(attrs={"step": "0.1"}))
    petal_length_min = forms.FloatField(required=False, min_value=0, label="Petal uzunluk (en az)",
                                        widget=forms.NumberInput(attrs={"step": "0.1"}))
    petal_length_max = forms.FloatField(required=False, min_value=0, label="Petal uzunluk (en çok)",
                                        widget=forms.NumberInput(attrs={"step": "0.1"}))
    petal_width_min = forms.FloatField(required=False, min_value=0, label="Petal genişlik (en az)",
                                       widget=forms.NumberInput(attrs={"step": "0.1"}))
    petal_width_max = forms.FloatField(required=False, min_value=0, label="Petal genişlik (en çok)",
                                       widget=forms.NumberInput(attrs={"step": "0.1"}))


class CSVImportForm(forms.Form):
    csv_file = forms.FileField(
        label="CSV dosyası",
        widget=forms.ClearableFileInput(attrs={"accept": ".csv,.data,text/csv"}),
    )
    replace_existing = forms.BooleanField(
        required=False,
        label="İçe aktarmadan önce mevcut tüm örnekleri sil",
    )
