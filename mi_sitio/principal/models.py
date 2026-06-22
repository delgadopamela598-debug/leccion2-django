from django.db import models

class Libro(models.Model):
    titulo = models.CharField(max_length=200)
    autor = models.CharField(max_length=100)
    
    # AQUÍ AGREGAS EL CAMPO NUEVO QUE PIDE LA ACTIVIDAD:
    isbn = models.CharField(max_length=13, blank=True, null=True)

    def __str__(self):
        return self.titulo