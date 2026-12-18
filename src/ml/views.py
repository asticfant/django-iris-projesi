from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier

from iris.models import IrisSample, IrisSpecies

from .forms import IrisPredictionForm


def _build_model(algorithm):
    if algorithm == "dt":
        return DecisionTreeClassifier(random_state=42), "Decision Tree"
    if algorithm == "rf":
        return RandomForestClassifier(n_estimators=100, random_state=42), "Random Forest"
    return KNeighborsClassifier(n_neighbors=5), "K-Nearest Neighbors (KNN)"


@login_required
def predict_view(request):
    form = IrisPredictionForm(request.POST or None)
    result = None
    error_message = None

    if request.method == "POST" and form.is_valid():
        rows = list(
            IrisSample.objects.values_list(
                "sepal_length",
                "sepal_width",
                "petal_length",
                "petal_width",
                "species__name",
            )
        )

        if len(rows) < 10:
            error_message = (
                "Tahmin için veritabanında yeterli örnek yok (en az 10 kayıt gerekli)."
            )
        else:
            X = [[float(r[0]), float(r[1]), float(r[2]), float(r[3])] for r in rows]
            y = [r[4] for r in rows]

            distinct_classes = set(y)
            if len(distinct_classes) < 2:
                error_message = "Tahmin için veritabanında en az 2 farklı tür olmalı."
            else:
                class_counts = {label: y.count(label) for label in distinct_classes}
                stratify_target = y if min(class_counts.values()) >= 2 else None

                X_train, X_test, y_train, y_test = train_test_split(
                    X,
                    y,
                    test_size=0.2,
                    random_state=42,
                    stratify=stratify_target,
                )

                algorithm = form.cleaned_data["algorithm"]
                model, algorithm_name = _build_model(algorithm)
                model.fit(X_train, y_train)

                accuracy = None
                if len(X_test) > 0:
                    y_pred_test = model.predict(X_test)
                    accuracy = round(accuracy_score(y_test, y_pred_test) * 100, 2)

                sample_features = [[
                    form.cleaned_data["sepal_length"],
                    form.cleaned_data["sepal_width"],
                    form.cleaned_data["petal_length"],
                    form.cleaned_data["petal_width"],
                ]]
                predicted_name = model.predict(sample_features)[0]
                species_obj = IrisSpecies.objects.filter(name=predicted_name).first()

                result = {
                    "algorithm_name": algorithm_name,
                    "predicted_name": predicted_name,
                    "species": species_obj,
                    "accuracy": accuracy,
                    "sample_count": len(rows),
                    "features": {
                        "sepal_length": form.cleaned_data["sepal_length"],
                        "sepal_width": form.cleaned_data["sepal_width"],
                        "petal_length": form.cleaned_data["petal_length"],
                        "petal_width": form.cleaned_data["petal_width"],
                    },
                }

    return render(
        request,
        "ml/predict.html",
        {
            "form": form,
            "result": result,
            "error_message": error_message,
        },
    )