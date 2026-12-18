# Helium para Android v2

Navegador Chromium real para Android con la identidad de Helium: nombre,
icono original, bienvenida «Te damos la bienvenida a Helium», núcleo
multiplataforma de Helium, uBlock Origin integrado y soporte de
extensiones, adaptado a pantalla táctil.

> Adaptación comunitaria para Android. No es una versión oficial de
> imputnet.

## Descarga

- `Helium-Android-arm64.apk` (208697323 bytes)
- SHA-256: `bc16b9a94c00e708888428188c17913a68e44f34b52ae7349c034bf475d6123c`
- Versión `159.0.8154.58` (`versionCode 1000499566`)
- Android 12 o superior, solo arm64

## Cambios en la v2

- **Icono corregido**: ahora el launcher muestra el icono original de
  Helium (cuadrado azul con asterisco blanco). La v1 mostraba un círculo
  de puntos porque el alias de icono activado por defecto no se había
  sustituido.
- Denominación «versión para Android» en Información y Versión.
- Se instala encima de la v1 conservando tus datos (misma firma,
  `versionCode` mayor).

## Instalación

1. Descarga el APK y verifica su SHA-256 si puedes.
2. Ábrelo desde Archivos/Descargas.
3. Permite instalar apps desde esa fuente solo para esa app.
4. Instala; si venías de la v1, tus datos se conservan.

## Limitaciones

- Sin actualizaciones automáticas oficiales; revisa este repo para nuevas
  versiones y no uses un Chromium desactualizado como navegador principal.
- Hereda funciones de tennessine (interfaz Android, contenedores,
  sincronización compatible con Firefox, extensiones).
- Código y build reproducible en el repositorio; la base upstream fijada
  está en `sources.lock.json`.
