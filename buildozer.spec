[app]

# Nombre de la app visible
title = Mi Juego

# Identificador del paquete, que debe ser único y con dominio inverso
package.name = mijuego

# Dominio (puede ser tu dominio o uno ficticio si solo es local)
package.domain = org.miempresa

# Directorio base del código fuente
source.dir = .

# Extensiones de archivo que se incluirán (python, imágenes, kv, atlas)
source.include_exts = py,png,jpg,kv,atlas

# Versión de la app (para Play Store o control de versiones)
version = 0.1

# Requisitos Python, incluye kivy y python3 siempre
requirements = python3,kivy

# Orientación de la app (portrait o landscape)
orientation = portrait

# Pantalla completa (0 = no, 1 = sí)
fullscreen = 0

# Arquitecturas Android a compilar (64 y 32 bits)
android.archs = arm64-v8a, armeabi-v7a

# Permisos Android (ejemplo internet si tu app la necesita)
# android.permissions = INTERNET

# Mantener pantalla encendida (ejemplo para juegos)
# android.wakelock = True

# Opción para aceptar automáticamente las licencias SDK (útil para CI)
# android.accept_sdk_license = True

# Especificar el tipo de APK en modo debug y release (apk es lo usual)
android.debug_artifact = apk
android.release_artifact = apk

# (Opcional) Icono app - descomenta y cambia ruta si tienes icono
# icon.filename = %(source.dir)s/assets/icon.png

# (Opcional) Presplash - imagen al inicio
# presplash.filename = %(source.dir)s/assets/presplash.png

# (Opcional) Añade dependencias extras, ej. para SQLite, requests, etc.
# requirements = python3,kivy,requests

