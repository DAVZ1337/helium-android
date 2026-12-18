# Changelog

## v2 — 2026-12-18

- Icono corregido en el launcher: la v1 dejaba intacto el alias de icono
  activado por defecto (Indigo), así que Samsung mostraba el círculo de
  puntos de tennessine sobre fondo azul. Ahora todos los alias, el icono
  adaptativo, el redondo y el monocromo/temático muestran el icono original
  de Helium (fondo azul `#3450d1` + asterisco blanco de seis brazos).
- Denominación visible: «versión para Android» en Información y Versión;
  el archivo pasa a llamarse `Helium-Android-arm64.apk`. La nota de
  adaptación comunitaria queda en README/NOTICE.
- `versionCode` 1000499565 → 1000499566, mismo paquete y misma firma:
  se instala encima de la v1 conservando los datos.
- Repo listo para GitHub con build reproducible y GitHub Actions.

## v1 — 2026-12-18

- Primera adaptación: Chromium Android (base tennessine
  v159.0.8154.58-1000499565) con nombre, icono y bienvenida de Helium.
- APK `Helium-Android-no-oficial-arm64.apk`, SHA-256
  `1c64f382db199a0af9f8d6c7747cafb2a3de8d274f0e021eec6d2b6127d507f6`.
