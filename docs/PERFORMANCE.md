# Rendimiento y tamaño — mediciones v2 → v3

Medido el 2026-12-18 sobre el APK v2 publicado
(`Helium-Android-arm64.apk`, 208.697.323 bytes, 4.243 entradas) y la v3
construida con la misma base y la misma clave de firma.

## De dónde sale el tamaño (v2)

| Parte | Entradas | Bytes en el APK | Compresión |
|---|---:|---:|---|
| Librerías nativas `.so` (arm64) | 4 | 108.473.145 | deflate |
| `resources.arsc` (recursos/idiomas Android) | 1 | 34.056.364 | almacenado (mmap) |
| Assets Chromium (`.pak`, `icudtl.dat`, snapshot) | ~330 | ~34.500.000 | almacenado (mmap) |
| DEX (`classes.dex`, `classes2.dex`, webapk) | 3 | 12.496.404 | almacenado (mmap) |
| `res/` (layouts, drawables, densidades) | 3.904 | 2.396.089 | mixta |
| Manifiesto y resto | — | ~18.000 | deflate |

La entrada mayor es `libchrome.so`: 235.801.160 bytes sin comprimir,
104.958.326 comprimidos en v2. Hay 81 idiomas en `assets/locales/*.pak`
(~25,2 MB) y densidades drawable hdpi→xxxhdpi más mipmap mdpi→xxxhdpi;
quitar idiomas o densidades recortaría tamaño pero rompería usuarios, así
que no se hace.

## Qué cambia en v3 (solo capa de adaptación)

1. **Deflate nivel 9** al reempaquetar las entradas que ya iban
   comprimidas (`scripts/build_apk.sh`). Las librerías nativas se extraen
   al instalar (`extractNativeLibs=true`), así que comprimir más solo
   reduce la descarga; el código instalado y la RAM no cambian.
   `libchrome.so` pasa de 104.958.326 a 104.667.229 bytes (−291.097).
2. **Fondo del icono adaptativo en WebP sin pérdida**
   (`scripts/adapt_helium.py`): un color sólido exacto (`#3450d1`) ocupa
   menos sin pérdida que con pérdida q95, en las 5 densidades.
3. `versionCode` 1000499566 → 1000499567, misma firma y paquete.

## Resultado medido

| | v2 | v3 |
|---|---:|---:|
| Tamaño APK | 208.697.323 | 208.394.219 |
| Diferencia | — | **−303.104 bytes (−0,15 %)** |
| SHA-256 | `bc16b9a9…6123c` | `6f2d088279809928fb64d0b5e44fa3991f4e4cfb9c86444d486ec9a056352818` |

Verificación v3: firma APK v3 correcta con el mismo certificado que v1/v2,
`zipalign -c -P 16` correcto, `aapt` confirma paquete, `versionCode
1000499567`, SDK 31/37 y arm64. DEX, librerías nativas, `.pak`,
`icudtl.dat` y snapshot son **byte a byte idénticos a la base**; frente a
v2 solo cambian el manifiesto (versionCode) y los 5 fondos de icono.

## Qué NO se ha tocado, y por qué

- **`resources.arsc`, DEX, `.pak` e `icudtl.dat` van almacenados sin
  comprimir a propósito**: Android/Chromium los mapea en memoria (mmap)
  directamente desde el APK. Comprimirlos reduciría la descarga pero
  obligaría a descomprimir al arrancar: más RAM y arranque más lento.
  Es justo lo contrario de lo buscado.
- **`extractNativeLibs=false`** ahorraría la copia extraída de las `.so`
  en disco, pero exigiría guardarlas sin comprimir y alineadas: el APK
  crecería ~130 MB. Descartado.
- **Arranque y RAM en ejecución** dependen del motor Chromium/tennessine
  (DEX y nativas), que esta adaptación no recompila. Sin recompilar desde
  fuente no hay ajuste seguro que acelere el arranque ni baje la RAM de
  forma medible; no se aplican flags mágicos. Las vías reales (Baseline
  Profile, PGO, flags GN) están en `ROADMAP.md` y exigen build upstream.
- Lo que sí ayuda en el móvil sin tocar el APK: pocas extensiones además
  de uBlock Origin (preinstalado), no restaurar decenas de pestañas al
  abrir y mantener la app actualizada.
