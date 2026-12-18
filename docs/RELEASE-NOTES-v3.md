# Helium para Android v3

Navegador Chromium real para Android con la identidad de Helium: nombre,
icono original, bienvenida «Te damos la bienvenida a Helium», núcleo
multiplataforma de Helium, uBlock Origin preinstalado y soporte de
extensiones, adaptado a pantalla táctil.

> Adaptación comunitaria para Android. No es una versión oficial de
> imputnet.

## Descarga

- `Helium-Android-arm64.apk` (208394219 bytes)
- SHA-256: `6f2d088279809928fb64d0b5e44fa3991f4e4cfb9c86444d486ec9a056352818`
- Versión `159.0.8154.58` (`versionCode 1000499567`)
- Android 12 o superior, solo arm64

## Cambios en la v3

- **APK más ligero**: 303104 bytes menos que la v2 (compresión máxima
  e iconos optimizados), sin tocar el motor Chromium ni uBlock Origin.
- Mediciones y límites honestos de rendimiento en `docs/PERFORMANCE.md`.
- Se instala encima de la v2 conservando tus datos (misma firma,
  `versionCode` mayor).

## Instalación

1. Descarga el APK y verifica su SHA-256 si puedes.
2. Ábrelo desde Archivos/Descargas.
3. Permite instalar apps desde esa fuente solo para esa app.
4. Instala; si venías de la v2, tus datos se conservan.

## Limitaciones

- Sin actualizaciones automáticas oficiales; revisa este repo para nuevas
  versiones y no uses un Chromium desactualizado como navegador principal.
- Hereda funciones de la base Android (interfaz táctil, contenedores,
  sincronización compatible con Firefox, extensiones).
- Todo el código de la app adaptada está en el repositorio; uBlock Origin
  va preinstalado dentro del APK.
