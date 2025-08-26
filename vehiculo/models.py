from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone

class Vehiculo(models.Model):
    patente = models.CharField(max_length=10, unique=True)
    modelo  = models.CharField(max_length=100)
    ano     = models.PositiveIntegerField()
    dueno   = models.CharField(max_length=100)

    def clean(self):
        year = timezone.now().year
        if self.ano < 1900 or self.ano > year + 1:
            raise ValidationError({'ano': f'El año debe estar entre 1900 y {year + 1}.'})
        if self.patente:
            self.patente = self.patente.upper()

    def __str__(self):
        return f"{self.patente} - {self.modelo} ({self.ano})"
