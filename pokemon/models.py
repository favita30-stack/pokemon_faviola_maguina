# modelos.py  de pokemon

from django.db import models


# Create your models here.

class Entrenador(models.Model):
    nombre = models.CharField(max_length=100)
    region = models.CharField(max_length=50)

    def __str__(self):
        return  "{} es de {}".format(self.nombre, self.region)


class EspeciePokemon(models.Model):
    nombre = models.CharField(max_length=80)
    numero_pokedex = models.PositiveIntegerField(unique=True)

    def __str__(self):
        return self.nombre  # Ejemplo: "Ash"

    search_fields = ("nombre",)
    ordering = ("numero_pokedex",)

class PokemonCapturado(models.Model):
    entrenador = models.ForeignKey(Entrenador, on_delete=models.CASCADE)
    especie = models.ForeignKey(EspeciePokemon, on_delete=models.PROTECT)
    apodo = models.CharField(max_length=80, blank=True)
    nivel = models.PositiveIntegerField(default=1)
    fecha_captura = models.DateField(null=True, blank=True)

    def __str__(self):
        # Combina los campos para que sea descriptivo
        return f"{self.especie} - {self.entrenador}"

    # admin.site.register([PokemonCapturado])
    class EspeciePokemon(models.Model):
        nombre = models.CharField(max_length=80)
        numero_pokedex = models.PositiveIntegerField(unique=True)

        def __str__(self):
            return self.nombre

