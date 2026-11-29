# HYBRID 24 — App Nativa Android (APK)

Proyecto listo para compilar tu aplicación **HYBRID 24** en formato `.apk` automáticamente usando **GitHub Actions** (sin instalar Android Studio).

## Archivos incluidos
- `www/index.html`: Aplicación completa con los 24 días del reto (74 km), rutinas de torso en casa (Sesiones A, B y C), temporizador de descanso con sonido, gráficas de peso/cintura y programación de alarmas nativas.
- `capacitor.config.json`: Configuración nativa de Android (`com.hybrid24.fitness`).
- `package.json`: Dependencias de Capacitor y notificaciones locales nativas (`@capacitor/local-notifications`).
- `scripts/patch-manifest.py`: Agrega automáticamente los permisos de alarmas exactas y notificaciones en Android 13/14/15.
- `.github/workflows/build-apk.yml`: Automatización en la nube que compila el `.apk` cada vez que subes cambios.

## Cómo generar tu APK en 3 minutos
1. Crea un repositorio nuevo en GitHub (puede ser **Privado** o **Público**).
2. Descomprime este `.zip` y sube todos los archivos (incluyendo la carpeta `.github/workflows/build-apk.yml`) a la raíz de tu repositorio.
3. Entra a la pestaña **Actions** de tu repositorio en GitHub y espera ~3 minutos a que termine el flujo **Compilar APK Android (HYBRID 24)**.
4. Entra al flujo completado, baja hasta la sección **Artifacts** y descarga **`HYBRID-24-APK`**.
5. Descomprime el archivo descargado en tu celular e instala `app-debug.apk`.
