# Registro reproducible de la adaptación

## v2 (2026-12-18)

### Base

- tennessine `v159.0.8154.58-1000499565`, commit
  `4213a79decf140147e4c3df7cf86aff9dcd7c63b`.
- Asset: `tennessine-159.0.8154.58-1000499565-arm64.apk`.
- SHA-256 verificado:
  `a8ce7132e70eb318b58f4f2c93e7d40224519bdba1e01e54f67bd2c959578299`.
- Helium oficial consultado en commit
  `e90dedf85ec38c4fdf6baf7374faedf627c8c736`; icono de
  `resources/branding/app_icon/raw.png` (copia en `assets/helium-icon.png`).

### Causa del icono incorrecto en la v1

El manifiesto activa por defecto el activity-alias
`org.chromium.chrome.browser.app_icon.Indigo`, cuyo icono adaptativo es el
círculo de puntos de tennessine sobre fondo índigo `#2d2d6b`. La v1 solo
sustituyó `ic_launcher`, `app_icon` y las capas `layered_app_icon*`, así que
el launcher de Samsung siguió mostrando el alias Indigo intacto.

### Procedimiento v2

1. Descargar el APK base fijado y verificar SHA-256 y firma.
2. Decodificar solo recursos/manifiesto con Apktool (`d -s`), sin tocar DEX.
3. Ejecutar `python3 scripts/adapt_helium.py build/decoded assets/helium-icon.png`:
   - Nombre visible tennessine → Helium en strings/plurals de todos los
     idiomas (161 archivos, 26520 sustituciones).
   - «Versión para Android» en Información/Versión (inglés y español).
   - Icono: fondo adaptativo azul Helium `#3450d1`, asterisco blanco
     extraído del icono oficial como capa foreground dentro de la zona
     segura, icono completo original para `app_icon`/bienvenida, y los 9
     XML de icono adaptativo (launcher, redondo y 7 alias) apuntando a
     esas capas. Monocromo/temático: asterisco vectorial de seis brazos.
4. Retirar temporalmente del manifiesto decodificado
   `zygotePreloadNativeLib` y `nativeService` (atributos de Android 17 que
   el framework de Apktool no conoce) y reconstruir con Apktool.
5. Restaurar el `AndroidManifest.xml` binario original de la base,
   parcheando solo el entero `versionCode` 1000499565 → 1000499566
   (única aparición en el binario), para que actualice la v1.
6. Alinear con `zipalign -f -P 16 4` y firmar con `apksigner` (v3) usando
   la misma clave RSA-4096 de la v1, guardada fuera del repo.
7. Verificar firma, alineación, `aapt dump badging`, XML de iconos del APK
   final y que DEX/nativas son idénticos a la base.

`scripts/build_apk.sh` automatiza todo el procedimiento; el workflow de
GitHub Actions lo ejecuta igual.

### Resultado v2

- APK: `Helium-Android-arm64.apk`
- Tamaño: 208697323 bytes.
- SHA-256: `bc16b9a94c00e708888428188c17913a68e44f34b52ae7349c034bf475d6123c`.
- Paquete: `io.github.zakius.tennessine`, versión `159.0.8154.58`,
  `versionCode 1000499566`, minSdk 31, targetSdk 37, solo `arm64-v8a`.
- Certificado de firma SHA-256:
  `c1f5b36816a4457832ca1dc30dad1cafedcd2319754745715b07eccfbcd5f48d`
  (el mismo de la v1: actualiza encima conservando datos).
- No modificado: `classes.dex`, `classes2.dex`, librerías nativas
  (incluido `libchrome.so`), assets `.pak`, motor Chromium y uBlock Origin.
- Verificación estática y de firma correcta; no ejecutado en emulador
  (VM x86_64 sin `/dev/kvm`, APK arm64). La v1 sí fue instalada y probada
  por el usuario en su Samsung; la v2 comparte motor y firma.

## v1 (2026-12-18)

- APK `Helium-Android-no-oficial-arm64.apk`, 208746527 bytes, SHA-256
  `1c64f382db199a0af9f8d6c7747cafb2a3de8d274f0e021eec6d2b6127d507f6`.
- Misma base y firma; `versionCode 1000499565`.
- Fallo conocido: icono del launcher con el círculo de puntos de
  tennessine (alias Indigo sin sustituir), corregido en la v2.
