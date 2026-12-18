from django import forms

ALGORITHM_CHOICES = [
    ("knn", "K-Nearest Neighbors (KNN)"),
    ("dt", "Decision Tree"),
    ("rf", "Random Forest"),
]


class IrisPredictionForm(forms.Form):
    sepal_length = forms.FloatField(
        label="Çanak Yaprak Uzunluğu (Sepal Length - cm)",
        min_value=0.1,
        max_value=15.0,
        widget=forms.NumberInput(attrs={"step": "0.01", "placeholder": "Örn: 5.1"}),
    )
    sepal_width = forms.FloatField(
        label="Çanak Yaprak Genişliği (Sepal Width - cm)",
        min_value=0.1,
        max_value=15.0,
        widget=forms.NumberInput(attrs={"step": "0.01", "placeholder": "Örn: 3.5"}),
    )
    petal_length = forms.FloatField(
        label="Taç Yaprak Uzunluğu (Petal Length - cm)",
        min_value=0.1,
        max_value=15.0,
        widget=forms.NumberInput(attrs={"step": "0.01", "placeholder": "Örn: 1.4"}),
    )
    petal_width = forms.FloatField(
        label="Taç Yaprak Genişliği (Petal Width - cm)",
        min_value=0.1,
        max_value=15.0,
        widget=forms.NumberInput(attrs={"step": "0.01", "placeholder": "Örn: 0.2"}),
    )
    algorithm = forms.ChoiceField(
        label="Algoritma Seçimi",
        choices=ALGORITHM_CHOICES,
        initial="knn",
        widget=forms.RadioSelect,
    )