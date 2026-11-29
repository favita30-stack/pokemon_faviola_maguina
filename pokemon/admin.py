from django.contrib import admin
from .models import Entrenador, EspeciePokemon, PokemonCapturado
from django.contrib import admin
from .models import Entrenador, EspeciePokemon, PokemonCapturado

#admin.site.register([EspeciePokemon, PokemonCapturado])

@admin.register(Entrenador)
class EntrenadorAdmin(admin.ModelAdmin):

   #list_display = ('id', 'nombre', 'region')  # Ajusta según los campos de tu modelo
    list_filter = ("region",)
    search_fields = ("nombre", "region")
    fields = ("region", "nombre")
    ordering = ("nombre",)
    list_per_page = 4

@admin.register(EspeciePokemon)
class EspeciePokemonAdmin(admin.ModelAdmin):
    list_display = ('id','nombre','numero_pokedex')  # Ajusta según los campos de tu modelo


@admin.register(PokemonCapturado)
class PokemonCapturadoAdmin(admin.ModelAdmin):
    list_display = ('id', 'entrenador', 'especie', 'apodo', 'nivel', 'fecha_captura')

