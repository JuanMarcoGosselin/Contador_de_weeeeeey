from django.db import models

# Create your models here.
class Usuario(models.Model):
    nombre = models.CharField(max_length=80) 
    id = models.AutoField(primary_key=True)

    def __str__(self):
        return self.nombre

class Frase(models.Model): 
    texto = models.CharField(max_length = 2500)
    id = models.AutoField(primary_key=True)
    palabras_totales = models.IntegerField()
    weyes = models.IntegerField()
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.id