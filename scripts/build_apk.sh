#!/usr/bin/env bash
# Reproducible adaptation build for Helium Android.
#
# Downloads (or reuses) the pinned tennessine arm64 APK, verifies its SHA-256,
# decodes resources with Apktool, applies scripts/adapt_helium.py, rebuilds,
# restores the original binary AndroidManifest.xml with versionCode+1,
# zipaligns and signs.
#
# Required environment:
#   APKTOOL_JAR          path to apktool.jar
#   ANDROID_BUILD_TOOLS  directory containing zipalign/apksigner/aapt
# Signing (one of):
#   ANDROID_KEYSTORE + ANDROID_KEYSTORE_PASSWORD + ANDROID_KEY_ALIAS
#     + ANDROID_KEY_PASSWORD     release signing
#   ALLOW_DEBUG_SIGNING=1         ephemeral test key (artifact is *-debug.apk)
# Optional:
#   BASE_APK   local pinned base APK (default: download to build/)
#   ICON_PNG   Helium icon (default: assets/helium-icon.png)
#   OUTPUT_APK output path (default: dist/Helium-Android-arm64.apk)
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

BASE_URL="https://github.com/zakius/tennessine/releases/download/v159.0.8154.58-1000499565/tennessine-159.0.8154.58-1000499565-arm64.apk"
BASE_SHA256="a8ce7132e70eb318b58f4f2c93e7d40224519bdba1e01e54f67bd2c959578299"
BASE_VERSION_CODE=1000499565
NEW_VERSION_CODE=1000499567

: "${APKTOOL_JAR:?Set APKTOOL_JAR to the Apktool jar path}"
: "${ANDROID_BUILD_TOOLS:?Set ANDROID_BUILD_TOOLS to the Android build-tools directory}"
ICON_PNG="${ICON_PNG:-assets/helium-icon.png}"
OUTPUT_APK="${OUTPUT_APK:-dist/Helium-Android-arm64.apk}"
mkdir -p build dist "$(dirname "$OUTPUT_APK")"

BASE_APK="${BASE_APK:-build/tennessine-base.apk}"
if [[ ! -f "$BASE_APK" ]]; then
  echo "Downloading pinned base APK..."
  curl -fL --retry 3 -o "$BASE_APK" "$BASE_URL"
fi
echo "$BASE_SHA256  $BASE_APK" | sha256sum -c -

rm -rf build/decoded
java -jar "$APKTOOL_JAR" d -s -f -o build/decoded "$BASE_APK"
python3 scripts/adapt_helium.py build/decoded "$ICON_PNG"

# Apktool's bundled framework does not know two Android 17 attributes.
# They are restored afterwards with the original binary manifest.
python3 - <<'PY'
import re
path = "build/decoded/AndroidManifest.xml"
text = open(path, encoding="utf-8").read()
for attr in ("zygotePreloadNativeLib", "nativeService"):
    text = re.sub(r'\s+n0:' + attr + r'="[^"]*"', "", text)
open(path, "w", encoding="utf-8").write(text)
PY

java -jar "$APKTOOL_JAR" b build/decoded -o build/helium-unsigned.apk

# Restore the original binary manifest (recovering the attributes above),
# patching only versionCode so the APK updates the previous release.
BASE_APK="$BASE_APK" python3 - <<PY
import os, struct, zipfile
manifest = bytearray(zipfile.ZipFile(os.environ["BASE_APK"]).read("AndroidManifest.xml"))
old = struct.pack("<I", $BASE_VERSION_CODE)
new = struct.pack("<I", $NEW_VERSION_CODE)
assert manifest.count(old) == 1, "versionCode not found exactly once"
manifest = manifest.replace(old, new)
zin = zipfile.ZipFile("build/helium-unsigned.apk")
with zipfile.ZipFile("build/helium-restored-manifest.apk", "w", zipfile.ZIP_DEFLATED) as zout:
    for item in zin.infolist():
        data = bytes(manifest) if item.filename == "AndroidManifest.xml" else zin.read(item.filename)
        # v3: maximum deflate for entries that are already compressed.
        # Native libraries are extracted at install (extractNativeLibs=true),
        # so stronger compression only shrinks the download, never runtime.
        # Stored entries stay stored: resources.arsc, DEX, .pak and icudtl
        # are memory-mapped from the APK and must not be compressed.
        level = 9 if item.compress_type == zipfile.ZIP_DEFLATED else None
        zout.writestr(item, data, compress_type=item.compress_type,
                      compresslevel=level)
PY

"$ANDROID_BUILD_TOOLS/zipalign" -f -P 16 4 \
  build/helium-restored-manifest.apk build/helium-aligned.apk

if [[ -n "${ANDROID_KEYSTORE:-}" ]]; then
  : "${ANDROID_KEYSTORE_PASSWORD:?Missing ANDROID_KEYSTORE_PASSWORD}"
  : "${ANDROID_KEY_ALIAS:?Missing ANDROID_KEY_ALIAS}"
  : "${ANDROID_KEY_PASSWORD:?Missing ANDROID_KEY_PASSWORD}"
  "$ANDROID_BUILD_TOOLS/apksigner" sign \
    --ks "$ANDROID_KEYSTORE" \
    --ks-pass "pass:$ANDROID_KEYSTORE_PASSWORD" \
    --ks-key-alias "$ANDROID_KEY_ALIAS" \
    --key-pass "pass:$ANDROID_KEY_PASSWORD" \
    --v1-signing-enabled false \
    --v2-signing-enabled true \
    --v3-signing-enabled true \
    --out "$OUTPUT_APK" build/helium-aligned.apk
elif [[ "${ALLOW_DEBUG_SIGNING:-}" == "1" ]]; then
  echo "WARNING: signing with an ephemeral debug key. This APK is for testing only" >&2
  echo "and cannot update a release-signed installation." >&2
  rm -f build/debug.keystore
  keytool -genkeypair -keystore build/debug.keystore -storepass android \
    -keypass android -alias androiddebugkey -keyalg RSA -keysize 2048 \
    -validity 365 -dname "CN=Helium Android debug,O=Debug,C=ES" >/dev/null
  "$ANDROID_BUILD_TOOLS/apksigner" sign \
    --ks build/debug.keystore --ks-pass pass:android \
    --ks-key-alias androiddebugkey --key-pass pass:android \
    --v1-signing-enabled false --v2-signing-enabled true \
    --v3-signing-enabled true \
    --out "$OUTPUT_APK" build/helium-aligned.apk
else
  echo "ERROR: no signing key configured." >&2
  echo "Set ANDROID_KEYSTORE/ANDROID_KEYSTORE_PASSWORD/ANDROID_KEY_ALIAS/ANDROID_KEY_PASSWORD," >&2
  echo "or ALLOW_DEBUG_SIGNING=1 for a test build." >&2
  exit 1
fi

"$ANDROID_BUILD_TOOLS/apksigner" verify --verbose --print-certs "$OUTPUT_APK"
"$ANDROID_BUILD_TOOLS/zipalign" -c -P 16 4 "$OUTPUT_APK"
"$ANDROID_BUILD_TOOLS/aapt" dump badging "$OUTPUT_APK" > build/badging.txt
sed -n '1,5p' build/badging.txt
sha256sum "$OUTPUT_APK"
echo "Built $OUTPUT_APK"
