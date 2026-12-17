from django.db import models


class IrisSpecies(models.Model):
    name = models.CharField(max_length=50, unique=True)
    common_name = models.CharField(max_length=100)
    native_region = models.CharField(max_length=100)
    bloom_season = models.CharField(max_length=50)
    description = models.TextField(blank=True)
    image_path = models.CharField(max_length=200, blank=True)

    class Meta:
        verbose_name = "Iris türü"
        verbose_name_plural = "Iris türleri"
        ordering = ["name"]

    def __str__(self):
        return self.name


class IrisSample(models.Model):
    sepal_length = models.FloatField()
    sepal_width = models.FloatField()
    petal_length = models.FloatField()
    petal_width = models.FloatField()
    species = models.ForeignKey(IrisSpecies, on_delete=models.PROTECT, related_name="samples")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Iris örneği"
        verbose_name_plural = "Iris örnekleri"
        ordering = ["id"]

    def __str__(self):
        return f"{self.species} - {self.sepal_length}"