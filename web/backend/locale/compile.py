"""Compile django.po -> django.mo sans avoir besoin de gettext.

Usage : python locale/compile.py
"""
import ast
import struct
from pathlib import Path

dossier = Path(__file__).parent / "fr" / "LC_MESSAGES"
entrees, cle = {}, None
for ligne in (dossier / "django.po").read_text(encoding="utf-8").splitlines():
    if ligne.startswith("msgid "):
        cle = ast.literal_eval(ligne[6:])
    elif ligne.startswith("msgstr ") and cle is not None:
        entrees[cle] = ast.literal_eval(ligne[7:])
        cle = None

entrees[""] = "Content-Type: text/plain; charset=UTF-8\n"
cles = sorted(entrees)
ids = [k.encode() for k in cles]
strs = [entrees[k].encode() for k in cles]
n = len(cles)
debut_ids = 7 * 4 + 16 * n
table_ids, table_strs, donnees = [], [], b""
for b in ids:
    table_ids.append((len(b), debut_ids + len(donnees)))
    donnees += b + b"\0"
for b in strs:
    table_strs.append((len(b), debut_ids + len(donnees)))
    donnees += b + b"\0"
sortie = struct.pack("7I", 0x950412DE, 0, n, 28, 28 + 8 * n, 0, 0)
for l, o in table_ids + table_strs:
    sortie += struct.pack("2I", l, o)
(dossier / "django.mo").write_bytes(sortie + donnees)
print(f"{n - 1} traductions compilées")
