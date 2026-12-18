# Archivos de la app Helium adaptada para Android

Estos son todos los archivos creados para la app adaptada. El APK firmado se publica en Releases; la clave de firma y su contraseña no se suben nunca al repositorio. uBlock Origin va preinstalado dentro del APK y su código no se copia aquí.

| Archivo | Bytes | SHA-256 |
|---|---:|---|
| `.github/workflows/android.yml` | 3966 | `84b3d5f50728b4a2964cc5a35bdb393566c19f4e3f614c5ac79744e124c93776` |
| `.gitignore` | 252 | `a119b1fc3685ba104051f58b6b00da016cd516402570274c9eb8173591ec2f32` |
| `CHANGELOG.md` | 1063 | `d2cd258fb3ec93b8e88fb5ded77a64aa1ffa1a0c9d95e97ad2521fa94cb2ff27` |
| `LICENSE` | 35072 | `7952925b3b9f6577548f235839d53694179d519cdf2af3b6fe996273cb239b2e` |
| `NOTICE` | 1141 | `0893f446b4f4234eba3de2b1e0c938859f7858edd9e0eeb7f8ca8f29ff522306` |
| `README.md` | 6996 | `891f7bfb9ca3a6e0daf257f4f3bff46df6c97254fbac2152fe5d0556f51eed5d` |
| `ROADMAP.md` | 1841 | `6a810a70bbb269fa91a39bae31279f29f81069e148b9887a081ee7a0f5a1d4f1` |
| `assets/helium-icon.png` | 13589 | `757f00b34f506cc7419437f62951dad7419e7270ae99658f7b554ba3a39f9edd` |
| `assets/icon-preview.png` | 26950 | `d1b532f50e3f63f542490769e3618189c10d11ebcc41afc2e5aaecc4f3d07762` |
| `docs/BUILD-RECORD.md` | 3595 | `48e1b78ac84ddb90a116a270d3f944c1487ed9731e7324030a6b578c9cd32a8c` |
| `docs/RELEASE-NOTES-v2.md` | 1620 | `764362073b56a94ebbad4dc3d453040caae6c1a3bae93a6d319406770caa5c52` |
| `docs/RELEASE-NOTES.md` | 1620 | `764362073b56a94ebbad4dc3d453040caae6c1a3bae93a6d319406770caa5c52` |
| `docs/SOURCE.md` | 4757 | `396b8c25be79f4e33641a5021c5994df51ec0426282e581e4fbf78742c869c9f` |
| `scripts/adapt_helium.py` | 7980 | `a680b4de07ec9a93d66e2af3d0ba1cda16ca2af32d9f73445159bd818cfa3bc2` |
| `scripts/build_apk.sh` | 5201 | `ef4175aa627ecdb1f7716e687bde5a80c9aa41977ea780011500f7f3f08e671b` |
| `sources.lock.json` | 3807 | `d5b0d76f9be72fe0ad6534566cb27293b31fef0aefed694a140314ba89f9fafd` |
| `upstream/README.md` | 3825 | `adec9d30c0b4e19716a1641cf94073fd2c000fc23f34987454fdd8245be4930f` |

## Qué hace cada parte

- `scripts/adapt_helium.py`: aplica nombre, icono original, bienvenida y textos de Helium sobre la base Android.
- `scripts/build_apk.sh`: descarga la base fijada, verifica su hash, adapta, alinea y firma el APK.
- `.github/workflows/android.yml`: Android CI que compila el APK en GitHub Actions y publica releases con tag cuando la firma está configurada.
- `assets/`: icono original de Helium y vista previa.
- `sources.lock.json`: versiones, commits y hashes exactos usados.
- `docs/`: registro de compilación, procedencia y notas de release.
