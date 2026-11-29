#url pokemon manager
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path("pokemon/", include("pokemon.urls")),
]

<!doctype html>
<html lang="es">
<body>
  <h1>{{ titulo }}</h1>
  <p>Bienvenido al catálogo de pokemones.</p>
</body>
</html>