from django.db import models


class City(models.Model):
    name = models.CharField("Город", max_length=100, unique=True)

    class Meta:
        verbose_name = "Город"
        verbose_name_plural = "Города"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Street(models.Model):
    city = models.ForeignKey(
        City,
        verbose_name="Город",
        on_delete=models.CASCADE,
        related_name="streets",
    )
    name = models.CharField("Адрес (улица)", max_length=150)

    class Meta:
        verbose_name = "Улица"
        verbose_name_plural = "Улицы"
        ordering = ["city__name", "name"]
        constraints = [
            models.UniqueConstraint(
                fields=["city", "name"], name="unique_street_in_city"
            )
        ]

    def __str__(self):
        return f"{self.city}, {self.name}"


class House(models.Model):
    street = models.ForeignKey(
        Street,
        verbose_name="Улица",
        on_delete=models.CASCADE,
        related_name="houses",
    )
    number = models.CharField("Номер дома", max_length=20)

    class Meta:
        verbose_name = "Дом"
        verbose_name_plural = "Дома"
        ordering = ["street__city__name", "street__name", "number"]
        constraints = [
            models.UniqueConstraint(
                fields=["street", "number"], name="unique_house_on_street"
            )
        ]

    def __str__(self):
        return f"{self.street}, д. {self.number}"
