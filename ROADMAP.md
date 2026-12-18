# Roadmap

## Velocidad de carga y arranque

Mediciones v2→v3 y qué no se puede tocar sin recompilar: `docs/PERFORMANCE.md`.

En esta adaptación no recompilamos Chromium, así que no hay un ajuste de
recursos/configuración seguro que acelere de verdad el motor sin tocar DEX
o nativas. Antes de optimizar, medir:

1. **Medir en el teléfono real** (Samsung del usuario):
   - Arranque en frío: `adb shell am start -W` sobre la actividad principal,
     5 repeticiones tras `am force-stop`, anotar `TotalTime`.
   - Carga de páginas: mismas 3 webs en Helium Android y en otro navegador
     Chromium del mismo móvil, misma red, caché fría y caliente.
   - Registrar versión, red y si uBlock Origin estaba activo.
2. **Ajustes seguros para el usuario** (sin tocar el APK):
   - Revisar extensiones instaladas: cada extensión suma coste de arranque.
   - Mantener uBlock Origin actualizado; sus listas afectan a la carga.
   - Evitar pestañas restauradas en masa al abrir.
3. **Mejoras futuras con recompilación** (requieren build desde fuente de
   tennessine/Chromium, no solo adaptación de recursos):
   - Baseline Profile / startup profile para Android.
   - Revisar flags GN de optimización y PGO del build upstream.
   - Evaluar `extractNativeLibs` y tamaño del APK (208 MB) con pruebas en
     dispositivo antes de cambiar nada.
4. **Actualizaciones**: seguir las releases de tennessine/Helium y publicar
   adaptaciones nuevas con `versionCode` mayor para no quedarse en un
   Chromium viejo.

## Otros

- Configurar los secretos de firma en GitHub Actions para releases
  automáticas compatibles con la firma actual.
- Probar cada release en un teléfono real antes de anunciarla: instalación
  encima de la anterior, icono en launcher, bienvenida, navegación,
  descargas y extensiones.
- Si imputnet publica Helium móvil oficial, este proyecto debería
  recomendar migrar a la versión oficial.
