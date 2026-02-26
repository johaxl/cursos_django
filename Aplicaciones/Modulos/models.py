from django.db import models
from Aplicaciones.Cursos.models import Cursos
# Create your models here.


class Modulos(models.Model):
    id = models.AutoField(primary_key=True)
    cursos = models.ForeignKey(Cursos, on_delete=models.CASCADE)
    titulo = models.CharField(max_length=100)
    contenido = models.TextField()
    orden = models.PositiveIntegerField()
    duracion_minutos = models.PositiveIntegerField()
    recurso_adicional = models.URLField(blank=True, null=True)
    activo = models.BooleanField(default=True)

    class Meta:
        ordering = ['orden']

    def __str__(self):
        return f"{self.orden}. {self.titulo} ({self.cursos.nombre})"