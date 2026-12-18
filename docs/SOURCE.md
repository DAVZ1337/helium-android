# Procedencia completa del código (SOURCE)

Este documento responde a la pregunta «¿dónde está todo el código del
navegador?» sin esconder nada. El APK se compone de cuatro capas:

1. **Nuestra adaptación** — en este repo: `scripts/`, `assets/`,
   `.github/workflows/android.yml`, `sources.lock.json`.
2. **tennessine** — Chromium para Android con el núcleo multiplataforma de
   Helium. Es la base compilada que adaptamos.
3. **Helium + uBlock Origin** — parches/identidad de Helium y el bloqueador
   integrado, tal como tennessine los incorpora.
4. **Chromium** — el motor. Decenas de GB: no cabe vendorizado en un repo
   normal de GitHub (límite de 100 MB por archivo y repos pensados para
   código, no para árboles de decenas de GB). Está referenciado con
   exactitud abajo para que cualquiera lo obtenga y compruebe que es el
   mismo.

## Referencias exactas

| Capa | Repositorio | Versión exacta |
| --- | --- | --- |
| Adaptación | este repo | release `v2`, APK SHA-256 `bc16b9a94c00e708888428188c17913a68e44f34b52ae7349c034bf475d6123c` |
| tennessine | https://github.com/zakius/tennessine | commit `4213a79decf140147e4c3df7cf86aff9dcd7c63b`, release `v159.0.8154.58-1000499565`, APK base SHA-256 `a8ce7132e70eb318b58f4f2c93e7d40224519bdba1e01e54f67bd2c959578299` |
| Helium | https://github.com/imputnet/helium | copia vendorizada en `upstream/helium/` del commit `e90dedf85ec38c4fdf6baf7374faedf627c8c736` (su `chromium_version.txt` dice `159.0.8154.112`). Ojo: tennessine fija Helium como submódulo en un tag anterior, el que corresponde a Chromium `159.0.8154.58`; la copia vendorizada es el Helium consultado para identidad/icono/textos |
| uBlock Origin | https://github.com/imputnet/uBlock | release `1.77.4-5` fijada en `helium/deps.ini`, zip `uBlock0_1.77.4-5.chromium.zip` SHA-256 `68c7014112b227071e2c754e3fe840d6f6c224b487584227abd6e2a4aba749da`, desempaquetado en `third_party/ublock` durante el build de tennessine. **Preinstalado/integrado en el APK** (verificado sin ejecutarlo: `assets/resources.pak` del APK v2 contiene sus cadenas internas), pero su código **no se copia a este repo por decisión expresa del propietario**; fuente oficial enlazada |
| dubna | https://github.com/zakius/dubna | submódulo de tennessine (Sync, contenedores); pendiente de vendorizar junto a tennessine |
| Chromium | https://chromium.googlesource.com/chromium/src | **tag `159.0.8154.58`** |

Cómo fija tennessine la versión de Chromium: su submódulo `helium/` está en
un tag de Helium y `helium/chromium_version.txt` contiene la versión; su
comando `check` hace un checkout shallow de ese tag exacto en
`chromium/src`. Para la release que adaptamos, ese tag es `159.0.8154.58`
(la misma versión que declara el APK). No consta un commit suelto distinto:
la referencia reproducible es el tag.

## Obtener Chromium exacto

Checkout shallow del tag (lo mismo que hace tennessine):

```bash
mkdir -p chromium/src && cd chromium/src
git init
git remote add origin https://chromium.googlesource.com/chromium/src.git
git fetch --depth=1 origin refs/tags/159.0.8154.58:refs/tags/159.0.8154.58
git checkout -f refs/tags/159.0.8154.58
```

Árbol completo compilable (depot_tools + gclient, decenas de GB):

```bash
git clone https://chromium.googlesource.com/chromium/tools/depot_tools.git
export PATH="$PWD/depot_tools:$PATH"
fetch --nohooks android   # o: fetch chromium, según la guía oficial
cd src
git checkout 159.0.8154.58
gclient sync -D --with_branch_heads --with_tags
```

Guía oficial: https://chromium.googlesource.com/chromium/src/+/main/docs/android_build_instructions.md

## Submódulo de Chromium

`.gitmodules` declara `upstream/chromium` apuntando a
`https://chromium.googlesource.com/chromium/src.git`, pero **eso solo es un
puntero**: el código no estaría dentro de este repo, solo una referencia al
commit del tag. Crear el gitlink de verdad exige un clon local con git
(`git submodule add https://chromium.googlesource.com/chromium/src.git upstream/chromium`
y fijarlo al commit del tag `159.0.8154.58`), algo que la subida por
snapshot de Muse no puede crear. Hasta que se haga, `.gitmodules` es
declarativo y no debe presentarse como «el código de Chromium está en el
repo», porque no está: está enlazado con su tag exacto.

## Verificación

- El APK base de tennessine se descarga en el build y se verifica contra su
  SHA-256 fijado (`scripts/build_apk.sh`, `sources.lock.json`).
- `classes.dex`, `classes2.dex` y las librerías nativas del APK final son
  byte a byte idénticos a la base: no tocamos el motor.
- Licencias: GPL-3.0 para la adaptación, Helium, tennessine y uBlock;
  Chromium es BSD-style. Ver `LICENSE`, `NOTICE` y las licencias dentro de
  cada copia upstream.
