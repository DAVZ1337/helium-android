# Fuentes upstream vendorizadas

Este directorio existe para que cualquiera pueda auditar de dónde sale el
navegador sin tener que fiarse de nosotros. Contiene copias literales de las
fuentes upstream que caben en un repositorio normal de GitHub, con sus
licencias originales intactas. No hemos modificado el código upstream dentro
de `upstream/`; nuestra adaptación vive en `scripts/` y se aplica sobre el
APK base en tiempo de build (ver `docs/SOURCE.md`).

## Qué hay aquí

| Ruta | Proyecto | Procedencia exacta | Estado |
| --- | --- | --- | --- |
| `upstream/helium/` | [Helium](https://github.com/imputnet/helium) de imputnet | commit `e90dedf85ec38c4fdf6baf7374faedf627c8c736` | Vendorizado: 1044 archivos, 14.076.212 bytes, sin `.git` |
| `upstream/tennessine/` | [tennessine](https://github.com/zakius/tennessine) | commit `4213a79decf140147e4c3df7cf86aff9dcd7c63b`, release `v159.0.8154.58-1000499565` | Pendiente de copiar (ver abajo): 188 archivos, 1.287.004 bytes medidos |
| `upstream/ublock/` | [imputnet/uBlock](https://github.com/imputnet/uBlock) | release fijada por Helium en `deps.ini`: `1.77.4-5`, zip SHA-256 `68c7014112b227071e2c754e3fe840d6f6c224b487584227abd6e2a4aba749da` | **No copiado por decisión del propietario**: el navegador lo lleva **preinstalado/integrado** en el APK, pero su código fuente no se copia a este repo; está en su fuente oficial enlazada |
| Chromium | [chromium/src](https://chromium.googlesource.com/chromium/src) | tag `159.0.8154.58` | **No vendorizado**: decenas de GB, no cabe en un repo normal. Referencia exacta en `docs/SOURCE.md` |

## uBlock Origin: preinstalado, código no copiado

Por decisión expresa del propietario, el código de uBlock **no** se copia a
este repositorio. El navegador sí lo lleva **preinstalado/integrado** en el
APK, tal como lo incorpora la base tennessine/Helium. Verificado sin
ejecutar el APK v2: su `assets/resources.pak` contiene las cadenas internas
de uBlock Origin, y la versión fijada por Helium en `deps.ini` es
`1.77.4-5` (zip SHA-256
`68c7014112b227071e2c754e3fe840d6f6c224b487584227abd6e2a4aba749da`).
Fuente oficial: https://github.com/imputnet/uBlock

## Por qué tennessine aún no está copiado

Al clonar tennessine para preparar esta vendorización, la
herramienta de seguridad de nuestro entorno marcó el contenido clonado como
riesgo de ejecución y nos prohibió copiarlo a otro repositorio sin
confirmación expresa del propietario tras ese aviso. El propietario autorizó
copiar todo el código del navegador (excepto uBlock), pero el clon volvió a
marcarse al procesarlo, así que la copia queda pendiente de esa confirmación
expresa final. Preferimos decirlo claramente a copiarlo a escondidas: en
cuanto se confirme, se copia tal cual en el commit de arriba y esta tabla se
actualiza. Mientras tanto, el código completo está en su repositorio
enlazado, en el commit indicado.

Además, tennessine usa dos submódulos que forman parte del navegador y
también deben vendorizarse para que la copia sea completa: `helium`
(el tag de Helium que fija la versión de Chromium) y
[dubna](https://github.com/zakius/dubna) (Sync compatible con Firefox,
contenedores y demás código compartido). Sin ellos, la copia de tennessine
no compila por sí sola.

## Qué modificamos nosotros

Nada dentro de `upstream/`. Nuestra adaptación (`scripts/adapt_helium.py`)
solo cambia recursos Android del APK ya compilado por tennessine: nombre
Helium en todos los idiomas, textos de bienvenida y «versión para Android»,
icono adaptativo/redondo/monocromo y alias de launcher, y el `versionCode`
del manifiesto. El motor Chromium, `classes.dex`, `classes2.dex` y las
librerías nativas son byte a byte idénticos a la base tennessine.

Esto sigue siendo una **adaptación comunitaria, no oficial de imputnet**.
