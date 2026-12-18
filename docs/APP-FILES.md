# Archivos de la app Helium adaptada para Android

Estos son todos los archivos creados para la app adaptada. El APK firmado se publica en Releases; la clave de firma y su contraseña no se suben nunca al repositorio. uBlock Origin va preinstalado dentro del APK y su código no se copia aquí.

| Archivo | Bytes | SHA-256 |
|---|---:|---|
| `.github/workflows/android.yml` | 3966 | `84b3d5f50728b4a2964cc5a35bdb393566c19f4e3f614c5ac79744e124c93776` |
| `.gitignore` | 252 | `a119b1fc3685ba104051f58b6b00da016cd516402570274c9eb8173591ec2f32` |
| `CHANGELOG.md` | 1591 | `d89615181d714c69d744ff845393ea5c4e6daf26a1674c400695304ca07049b7` |
| `LICENSE` | 35072 | `7952925b3b9f6577548f235839d53694179d519cdf2af3b6fe996273cb239b2e` |
| `NOTICE` | 1141 | `0893f446b4f4234eba3de2b1e0c938859f7858edd9e0eeb7f8ca8f29ff522306` |
| `README.md` | 7281 | `7b1b71246486d4673c6c52f71daa98359b92379bd03787f69e8c43f374e1cf66` |
| `ROADMAP.md` | 1925 | `5c14c5aa519ae27f63de3e41de4225990c081e0c06c9abb7ee527c0cf49dbb86` |
| `assets/helium-icon.png` | 13589 | `757f00b34f506cc7419437f62951dad7419e7270ae99658f7b554ba3a39f9edd` |
| `assets/icon-preview.png` | 26950 | `d1b532f50e3f63f542490769e3618189c10d11ebcc41afc2e5aaecc4f3d07762` |
| `docs/APP-FILES.md` | — | (este inventario) |
| `docs/BUILD-RECORD.md` | 3595 | `48e1b78ac84ddb90a116a270d3f944c1487ed9731e7324030a6b578c9cd32a8c` |
| `docs/PERFORMANCE.md` | 3461 | `bfbf6c2276ca456053a2b4442115a1701be2fa97f48ba5ee175a2eed5247e881` |
| `docs/RELEASE-NOTES-v2.md` | 1620 | `764362073b56a94ebbad4dc3d453040caae6c1a3bae93a6d319406770caa5c52` |
| `docs/RELEASE-NOTES.md` | 1620 | `764362073b56a94ebbad4dc3d453040caae6c1a3bae93a6d319406770caa5c52` |
| `docs/SOURCE.md` | 4757 | `396b8c25be79f4e33641a5021c5994df51ec0426282e581e4fbf78742c869c9f` |
| `scripts/adapt_helium.py` | 8177 | `0bc0781d17ba71cfccb0ecf16b3333d49614d4a6eb489370caa06dbc49fb3c9f` |
| `scripts/build_apk.sh` | 5687 | `4d5f79a23d898d919d645b4ab37fbac2bdda7a29bc4bbc2dbc76a5f586991efc` |
| `sources.lock.json` | 3807 | `d5b0d76f9be72fe0ad6534566cb27293b31fef0aefed694a140314ba89f9fafd` |
| `upstream/README.md` | 3825 | `adec9d30c0b4e19716a1641cf94073fd2c000fc23f34987454fdd8245be4930f` |

## Qué hace cada parte

- `scripts/adapt_helium.py`: aplica nombre, icono original, bienvenida y textos de Helium sobre la base Android.
- `scripts/build_apk.sh`: descarga la base fijada, verifica su hash, adapta, reempaqueta con deflate máximo, alinea y firma el APK.
- `.github/workflows/android.yml`: Android CI que compila el APK en GitHub Actions y publica releases con tag cuando la firma está configurada.
- `assets/`: icono original de Helium y vista previa.
- `sources.lock.json`: versiones, commits y hashes exactos usados.
- `docs/`: registro de compilación, procedencia, rendimiento y notas de release.
