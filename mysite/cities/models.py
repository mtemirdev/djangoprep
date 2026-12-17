
from django.db import models


class City(models.Model):
    name = models.CharField("Название", max_length=100, unique=True)
    country = models.CharField("Страна", max_length=100)
    population = models.PositiveIntegerField("Население")
    is_capital = models.BooleanField("Столица", default=False)
    founded_year = models.PositiveIntegerField(
        "Год основания",
        null=True,
        blank=True
    )
    description = models.TextField("Описание", blank=True)
    website = models.URLField(
        "Официальный сайт",
        null=True,
        blank=True
    )

    class Meta:
        verbose_name = "Город"
        verbose_name_plural = "Города"
        ordering = ["name"]

    def __str__(self):
        return self.name
