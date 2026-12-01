"""Redimensionnement automatique des photos envoyées depuis l'admin.

Le patron peut envoyer directement les photos de son téléphone (souvent
4000 px et plusieurs Mo) : elles sont réduites à MAX_SIDE px et
recompressées pour que le site reste rapide.
"""
from io import BytesIO
from pathlib import Path

from django.core.files.base import ContentFile
from PIL import Image, ImageOps

MAX_SIDE = 2000


def optimise(field_file):
    if not field_file or getattr(field_file, "_committed", True):
        return  # rien de nouveau à traiter
    name = Path(field_file.name).name
    if name.lower().endswith((".svg", ".gif")):
        return
    try:
        img = Image.open(field_file)
        img = ImageOps.exif_transpose(img)  # respecte la rotation du téléphone
    except Exception:
        return
    img.thumbnail((MAX_SIDE, MAX_SIDE), Image.LANCZOS)
    buf = BytesIO()
    has_alpha = img.mode in ("RGBA", "LA") or (img.mode == "P" and "transparency" in img.info)
    if has_alpha:
        img.save(buf, format="PNG", optimize=True)
        ext = ".png"
    else:
        img.convert("RGB").save(buf, format="JPEG", quality=85, optimize=True, progressive=True)
        ext = ".jpg"
    field_file.save(Path(name).stem + ext, ContentFile(buf.getvalue()), save=False)
