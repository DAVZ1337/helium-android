#!/usr/bin/env python3
"""Adapt decoded tennessine resources to Helium branding (v2).

Input is an Apktool-decoded APK directory. This script intentionally does not
modify DEX, native libraries, Chromium .pak assets, or the Android package.

v2 fixes the launcher icon properly: the base APK enables an activity-alias
(Indigo) whose adaptive icon is a circle of dots on indigo. Replacing only
ic_launcher/app_icon therefore did not change what Samsung Launcher showed.
All launcher aliases are now pointed at a real Helium adaptive icon:
Helium-blue background layer + white six-arm asterisk foreground layer,
plus a matching monochrome/themed layer.
"""
from pathlib import Path
import math
import re
import sys

from PIL import Image

root = Path(sys.argv[1]).resolve()
icon_path = Path(sys.argv[2]).resolve()
res = root / "res"

# Visible product-name substitution in every Android locale. Package names and
# authorities are not in values XML and therefore remain untouched.
changed_files = 0
replacements = 0
for xml in list(res.glob("values*/strings.xml")) + list(res.glob("values*/plurals.xml")):
    text = xml.read_text(encoding="utf-8")
    new, count = re.subn(r"[Tt]ennessine", "Helium", text)
    if count:
        xml.write_text(new, encoding="utf-8")
        changed_files += 1
        replacements += count

# User-facing denomination: "Android version" in About/version. The honest
# community/unofficial note lives in the README/NOTICE, not in the app name.
special = {
    "values/strings.xml": [
        (">About Helium<", ">About Helium (Android version)<"),
        (">Version %1$s<", ">Version %1$s · Android version<"),
    ],
    "values-es/strings.xml": [
        (">Información de Helium<", ">Información de Helium (versión para Android)<"),
        (">Versión %1$s<", ">Versión %1$s · Versión para Android<"),
    ],
    "values-es-rUS/strings.xml": [
        (">Información de Helium<", ">Información de Helium (versión para Android)<"),
        (">Versión %1$s<", ">Versión %1$s · Versión para Android<"),
    ],
}
for rel, pairs in special.items():
    path = res / rel
    if not path.exists():
        continue
    text = path.read_text(encoding="utf-8")
    for old, new in pairs:
        text = text.replace(old, new)
    path.write_text(text, encoding="utf-8")

source = Image.open(icon_path).convert("RGBA")
HELIUM_BLUE = (52, 80, 209, 255)  # sampled from the official icon


def extract_asterisk() -> Image.Image:
    """White asterisk on transparency, extracted from the official icon."""
    width, height = source.size
    out = Image.new("RGBA", source.size, (255, 255, 255, 0))
    src = source.load()
    dst = out.load()
    for y in range(height):
        for x in range(width):
            r, g, b, a = src[x, y]
            if a == 0:
                continue
            # Blue background has min channel 52; the asterisk is ~251.
            whiteness = (min(r, g, b) - 52) / (251 - 52)
            alpha = max(0.0, min(1.0, whiteness)) * (a / 255.0)
            if alpha > 0:
                dst[x, y] = (255, 252, 255, round(alpha * 255))
    bbox = out.getchannel("A").getbbox()
    return out.crop(bbox)


asterisk = extract_asterisk()


def save_webp(image: Image.Image, target: Path):
    # Existing Chromium icon resources are extensionless WebP files.
    image.save(target, "WEBP", quality=95, method=6)


def target_size(target: Path):
    with Image.open(target) as old:
        return old.size


def save_full_icon(target: Path):
    """Original Helium icon, transparent corners preserved."""
    save_webp(source.resize(target_size(target), Image.Resampling.LANCZOS), target)


def save_background(target: Path):
    """Full-bleed Helium-blue adaptive-icon background layer.

    A solid colour compresses far better as lossless WebP than as lossy
    q95, and lossless keeps the exact Helium blue (v3 size optimisation).
    """
    image = Image.new("RGBA", target_size(target), HELIUM_BLUE)
    image.save(target, "WEBP", lossless=True, method=6)


def save_foreground(target: Path):
    """Asterisk centred inside the adaptive-icon safe zone (72/108)."""
    size = target_size(target)
    canvas = Image.new("RGBA", size, (0, 0, 0, 0))
    # The launcher shows the central 72dp of the 108dp canvas. 48% of the
    # canvas therefore matches the asterisk proportion in the original icon.
    target_h = round(size[1] * 0.48)
    scale = target_h / asterisk.height
    target_w = round(asterisk.width * scale)
    resized = asterisk.resize((target_w, target_h), Image.Resampling.LANCZOS)
    canvas.alpha_composite(
        resized, ((size[0] - target_w) // 2, (size[1] - target_h) // 2)
    )
    save_webp(canvas, target)


icon_files = []
for target in sorted(res.glob("mipmap-*/app_icon")):
    save_full_icon(target)
    icon_files.append(target)
for target in sorted(res.glob("drawable*/APKTOOL_RENAMED_0x7f090290")):
    save_full_icon(target)  # first-run/welcome icon
    icon_files.append(target)
for target in sorted(res.glob("mipmap-*/layered_app_icon_background")):
    save_background(target)
    icon_files.append(target)
for target in sorted(res.glob("mipmap-*/layered_app_icon")):
    save_foreground(target)
    icon_files.append(target)

# Every adaptive icon the launcher can pick: the application icon, the round
# icon and all app-icon activity-aliases (Black, Clear, ClearBlack, Crimson,
# Indigo [enabled by default], Teal, White). In v1 the aliases were left
# untouched, so the enabled Indigo alias showed tennessine's dot circle.
ADAPTIVE_ICON_XML = """<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@mipmap/layered_app_icon_background" />
    <foreground android:drawable="@mipmap/layered_app_icon" />
    <monochrome android:drawable="@drawable/APKTOOL_RENAMED_0x7f090749" />
</adaptive-icon>
"""
adaptive_files = []
for rel in (
    "drawable/ic_launcher.xml",
    "drawable/ic_launcher_round.xml",
    "drawable/APKTOOL_RENAMED_0x7f090130.xml",  # Black alias
    "drawable/APKTOOL_RENAMED_0x7f090131.xml",  # Clear alias
    "drawable/APKTOOL_RENAMED_0x7f090132.xml",  # ClearBlack alias
    "drawable/APKTOOL_RENAMED_0x7f090133.xml",  # Crimson alias
    "drawable/APKTOOL_RENAMED_0x7f090136.xml",  # Indigo alias (enabled)
    "drawable/APKTOOL_RENAMED_0x7f090137.xml",  # Teal alias
    "drawable/APKTOOL_RENAMED_0x7f090138.xml",  # White alias
):
    path = res / rel
    if path.exists():
        path.write_text(ADAPTIVE_ICON_XML, encoding="utf-8")
        adaptive_files.append(path)

# Vector asterisk for monochrome/themed icons and the old dot foregrounds.
points = []
for i in range(12):
    angle = math.radians(-90 + i * 30)
    radius = 33 if i % 2 == 0 else 12
    points.append((54 + radius * math.cos(angle), 54 + radius * math.sin(angle)))
path_data = "M" + "L".join(f"{x:.2f},{y:.2f}" for x, y in points) + "Z"


def write_asterisk_vector(rel: str, color: str):
    path = res / rel
    if not path.exists():
        return False
    path.write_text(
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<vector xmlns:android="http://schemas.android.com/apk/res/android" '
        'android:height="108dp" android:width="108dp" '
        'android:viewportWidth="108" android:viewportHeight="108">\n'
        f'    <path android:fillColor="{color}" android:pathData="{path_data}" />\n'
        "</vector>\n",
        encoding="utf-8",
    )
    return True


vector_files = []
for rel, color in (
    ("drawable/APKTOOL_RENAMED_0x7f090749.xml", "#000000"),  # monochrome
    ("drawable/APKTOOL_RENAMED_0x7f090134.xml", "#000000"),  # old dot fg
    ("drawable/APKTOOL_RENAMED_0x7f090135.xml", "#ffffff"),  # old dot fg
):
    if write_asterisk_vector(rel, color):
        vector_files.append(rel)

print(f"string_files_changed={changed_files}")
print(f"product_name_replacements={replacements}")
print(f"icon_files_replaced={len(icon_files)}")
print(f"adaptive_icon_xml_replaced={len(adaptive_files)}")
print(f"asterisk_vectors_replaced={len(vector_files)}")
for target in icon_files + adaptive_files:
    print(target.relative_to(root))
