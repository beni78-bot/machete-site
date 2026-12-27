# -*- coding: utf-8 -*-
"""Découpe les poses de Tmee de la planche de référence (copie de
SpecialDay-SaaS/docs/cahier des charges/MACHETTE AI/MACHETE_Tmee_planche_reference.png) en WebP à fond transparent.
Aucun redessin : on retire seulement le fond blanc des cartes (remplissage depuis les bords, puis bord adouci).
Usage (depuis le dossier site) : py -I _generateur/tmee/decouper.py"""
from pathlib import Path
import numpy as np
from PIL import Image
from collections import deque

ICI = Path(__file__).resolve().parent
SORTIE = ICI.parent.parent / "assets" / "tmee"
# (nom, boîte dans la planche 1440 × 1600) : poses sur fond blanc pur
POSES = {
    "calme":    (165, 840, 355, 1030),
    "joyeux":   (620, 840, 810, 1030),
    "vigilant": (1075, 840, 1265, 1030),
    "critique": (135, 1170, 385, 1425),
    "rassure":  (620, 1235, 810, 1425),
}

# Poses validées le 27/12/2026 : calme, joyeux, vigilant, rassure. Critique reste inutilisé : pas de fichier sur le site.
NON_PUBLIEES = {"critique"}
# Zones de texte de la planche qui débordent dans une boîte (mot « Critique »)
EFFACER = {POSES["critique"]: [(135, 1170, 180, 1200)]}


def remplir_depuis_bords(proche):
    h, w = proche.shape
    fond = np.zeros_like(proche)
    file = deque((y, x) for y in range(h) for x in (0, w - 1)) 
    file.extend((y, x) for x in range(w) for y in (0, h - 1))
    while file:
        y, x = file.popleft()
        if 0 <= y < h and 0 <= x < w and proche[y, x] and not fond[y, x]:
            fond[y, x] = True
            file.extend(((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)))
    return fond


def dilater(m, n):
    for _ in range(n):
        r = m.copy()
        r[1:] |= m[:-1]; r[:-1] |= m[1:]; r[:, 1:] |= m[:, :-1]; r[:, :-1] |= m[:, 1:]
        m = r
    return m


def decouper(planche, boite):
    a = np.asarray(planche.crop(boite).convert("RGB")).astype(np.float32)
    for ex0, ey0, ex1, ey1 in EFFACER.get(boite, []):   # légende de la planche, pas le personnage
        a[ey0 - boite[1]:ey1 - boite[1], ex0 - boite[0]:ex1 - boite[0]] = 255
    d = (255 - a).max(axis=2)                         # écart au blanc
    proche = d < 10
    fond = remplir_depuis_bords(proche)
    bande = dilater(fond, 2) & ~fond
    alpha = np.ones(d.shape, np.float32)
    alpha[fond] = 0
    alpha[bande] = np.clip(d[bande] / 60.0, 0, 1)
    # retire le blanc mélangé au bord (couleur « dé-multipliée »)
    sur = np.maximum(alpha, 1e-3)[..., None]
    rgb = np.clip((a - (1 - alpha[..., None]) * 255) / sur, 0, 255)
    rgba = np.dstack([rgb, alpha * 255]).astype(np.uint8)
    img = Image.fromarray(rgba, "RGBA")
    x0, y0, x1, y1 = img.getbbox()
    m = 4
    return img.crop((max(x0 - m, 0), max(y0 - m, 0), min(x1 + m, img.width), min(y1 + m, img.height)))


def main():
    SORTIE.mkdir(parents=True, exist_ok=True)
    planche = Image.open(ICI / "planche_reference.png")
    for nom, boite in POSES.items():
        if nom in NON_PUBLIEES:
            continue
        img = decouper(planche, boite)
        f = SORTIE / f"tmee-{nom}.webp"
        img.save(f, "WEBP", quality=90, method=6, alpha_quality=100)
        print(f.name, img.size, f.stat().st_size, "octets")


if __name__ == "__main__":
    main()
