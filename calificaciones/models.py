from django.db import models
from django.contrib.auth.models import User

class RegistroCalificacion(models.Model):
    asignatura = models.CharField(max_length=100)
    nota_obtenida = models.DecimalField(max_digits=5, decimal_places=2)
    fecha_evaluacion = models.DateField()
    usuario_registro = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.asignatura} - {self.nota_obtenida}"


