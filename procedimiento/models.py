from django.db import models

class Procedimiento(models.Model):
    nombre      = models.CharField(max_length=120)
    descripcion = models.TextField()
    mecanico    = models.ForeignKey('mecanico.Mecanico', on_delete=models.PROTECT, related_name='procedimientos')
    vehiculo    = models.ForeignKey('vehiculo.Vehiculo', on_delete=models.CASCADE, related_name='procedimientos')

    def __str__(self):
        return self.nombre