# Helium para Android

<p align="center">
  <img src="assets/icon-preview.png" width="160" alt="Icono de Helium para Android">
</p>

Navegador **Chromium real para Android** con la identidad de
[Helium](https://github.com/imputnet/helium): nombre, icono original,
bienvenida «Te damos la bienvenida a Helium», núcleo multiplataforma de
Helium, uBlock Origin integrado y soporte de extensiones, adaptado a
pantalla táctil.

> **Nota honesta:** es una adaptación comunitaria para Android. No es una
> versión oficial de imputnet y no debe presentarse como tal. Helium oficial
> es hoy un navegador de escritorio (Windows, macOS y Linux); su versión
> móvil oficial está planeada pero aún no publicada.

## Descarga

El APK se publica como **asset de GitHub Releases** (no dentro del árbol git,
porque pesa ~208 MB y GitHub rechaza archivos de más de 100 MB en repos
normales):

- Archivo: `Helium-Android-arm64.apk`
- Versión: `159.0.8154.58` (`versionCode 1000499566`)
- Android 12 o superior (API 31+), solo `arm64-v8a`
- SHA-256: `bc16b9a94c00e708888428188c17913a68e44f34b52ae7349c034bf475d6123c`

La **v3** (preparada, pendiente de release) reduce el APK a 208.394.219
bytes (−303.104) con deflate máximo y el fondo del icono en WebP sin
pérdida, sin tocar DEX, nativas ni `.pak`. Mediciones y límites honestos
de arranque/RAM en [`docs/PERFORMANCE.md`](docs/PERFORMANCE.md).

### Instalación

1. Descarga el APK desde Releases y verifica su SHA-256 si puedes.
2. Ábrelo desde Archivos/Descargas.
3. Android pedirá permitir instalar apps desde esa fuente; actívalo solo
   para esa app y vuelve a desactivarlo después si quieres.
4. Si ya tenías la primera versión de esta adaptación, esta se instala
   encima conservando tus datos (mismo paquete y misma firma, `versionCode`
   mayor).
5. Si tenías tennessine instalado, Android no instalará encima por tener
   otra firma: habría que desinstalarlo antes, perdiendo sus datos locales
   si no tienes copia.

## Qué código hay en este repo y qué no cabe

Queremos que se pueda auditar todo, así que el código está así:

| Ruta | Contenido |
| --- | --- |
| `scripts/adapt_helium.py` | Nuestra adaptación de recursos: nombre Helium, bienvenida, icono y alias de launcher, textos «versión para Android» |
| `scripts/build_apk.sh` | Build reproducible: descarga y verifica la base, decodifica, adapta, reconstruye, restaura manifiesto, alinea y firma |
| `.github/workflows/android.yml` | GitHub Actions: build en push/PR/manual y release en tags `v*` |
| `upstream/helium/` | **Copia literal de [Helium](https://github.com/imputnet/helium)** (commit `e90dedf…`, 1044 archivos) con su licencia |
| `upstream/README.md` | Procedencia de cada fuente upstream y estado de la vendorización |
| `docs/SOURCE.md` | Procedencia completa capa a capa, con commits/tags exactos |
| `sources.lock.json` | Fuentes fijadas con commits, releases y hashes |

Lo que **no** está copiado dentro, dicho claramente:

- **[tennessine](https://github.com/zakius/tennessine)** `v159.0.8154.58-1000499565`
  (commit `4213a79…`): es la base del navegador. Su copia a `upstream/`
  está autorizada por el propietario y medida, pendiente de un paso de
  confirmación descrito en `upstream/README.md`; mientras tanto su código
  completo está en su repo, en ese commit exacto. El build descarga el APK
  base de tennessine y verifica su SHA-256.
- **[uBlock Origin](https://github.com/imputnet/uBlock)** `1.77.4-5`: va
  **preinstalado/integrado en el APK**, pero su código no se copia a este
  repo por decisión expresa del propietario; su fuente oficial es el enlace
  anterior.
- **Chromium** `159.0.8154.58`: el motor. Su árbol completo ocupa decenas
  de GB y no cabe en un repositorio normal de GitHub. No fingimos que está
  dentro: `docs/SOURCE.md` da el tag exacto y cómo obtenerlo, y
  `.gitmodules` solo declara el puntero.

No modificamos el motor Chromium: `classes.dex`, `classes2.dex` y las
librerías nativas del APK final son byte a byte idénticos a la base. Solo
cambian recursos Android (nombre, textos, iconos) y el `versionCode` del
manifiesto. Y sigue siendo una **adaptación comunitaria, no oficial de
imputnet**.

## Compilar

Requisitos: JDK 17, Python 3 con Pillow, Apktool 3.0.3 y Android
Build Tools (`zipalign`, `apksigner`, `aapt`).

```bash
export APKTOOL_JAR=/ruta/apktool.jar
export ANDROID_BUILD_TOOLS=/ruta/android-sdk/build-tools/36.1.0

# Build de prueba con clave efímera (no actualiza instalaciones release)
ALLOW_DEBUG_SIGNING=1 OUTPUT_APK=dist/Helium-Android-arm64-debug.apk \
  bash scripts/build_apk.sh

# Build firmada de release
export ANDROID_KEYSTORE=/ruta/release.keystore
export ANDROID_KEYSTORE_PASSWORD=...
export ANDROID_KEY_ALIAS=...
export ANDROID_KEY_PASSWORD=...
bash scripts/build_apk.sh
```

El script descarga la base fijada de tennessine, verifica su SHA-256,
aplica la adaptación, alinea con `zipalign -P 16` y firma con
`apksigner` (v3). Nunca subas tu keystore ni contraseñas al repo:
`.gitignore` ya los excluye.

## GitHub Actions y releases

El workflow `.github/workflows/android.yml`:

- En **push a main, pull requests y ejecución manual**: construye el APK y
  lo sube como artifact `helium-android-apk`.
- En **tags `v*`**: construye el APK firmado y crea o actualiza la GitHub
  Release adjuntándolo, usando las notas de `docs/RELEASE-NOTES-<tag>.md`
  si existen.

### Secretos de firma

Para firmar releases en Actions configura estos secretos en
**Settings → Secrets and variables → Actions**:

| Secreto | Valor |
| --- | --- |
| `ANDROID_KEYSTORE_BASE64` | Tu keystore codificado en base64 (`base64 -w0 release.keystore`) |
| `ANDROID_KEYSTORE_PASSWORD` | Contraseña del keystore |
| `ANDROID_KEY_ALIAS` | Alias de la clave |
| `ANDROID_KEY_PASSWORD` | Contraseña de la clave |

Sin secretos, los builds normales generan un APK de prueba firmado con
clave debug efímera (`Helium-Android-arm64-debug.apk`), que **no** puede
actualizar una instalación firmada de release. Los tags `v*` sin secretos
fallan con un mensaje claro en vez de publicar algo mal firmado.

La primera release se publica con el APK v2 ya firmado localmente
(SHA-256 arriba); cuando configures los secretos con esa misma clave,
Actions podrá firmar las siguientes de forma compatible.

## Limitaciones

- Adaptación comunitaria, no oficial de imputnet; firma propia y sin
  actualizaciones automáticas oficiales.
- Hereda funciones de tennessine que no son idénticas al Helium de
  escritorio (interfaz Android, barra configurable, contenedores,
  sincronización compatible con Firefox, extensiones). tennessine es un
  proyecto personal y volátil.
- El paquete interno sigue siendo `io.github.zakius.tennessine` para no
  romper autoridades, permisos e intents internos.
- Revisa permisos y ajustes de sincronización, contraseñas y extensiones
  antes de usarlo como navegador principal. Un navegador desactualizado es
  un riesgo: actualiza cuando haya versiones nuevas.

## Licencia y créditos

GPL-3.0 (ver `LICENSE` y `NOTICE`). Crédito a
[Helium](https://github.com/imputnet/helium) de imputnet,
[tennessine](https://github.com/zakius/tennessine),
[uBlock Origin](https://github.com/imputnet/uBlock) y el proyecto Chromium.
