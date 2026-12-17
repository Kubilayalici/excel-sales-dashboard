"""Özgün panelin aylık adetlerini korur. Tohum ham satır sırasını belirler."""

import random
from dosyalar import RAW, save

SEED = 202602
MONTHS = [
    "Ocak 2026",
    "Şubat 2026",
    "Mart 2026",
    "Nisan 2026",
    "Mayıs 2026",
    "Haziran 2026",
]
REGIONS = ["Marmara", "Ege", "İç Anadolu", "Akdeniz"]
# Kategori, satış fiyatı, maliyet (TL)
PRODUCTS = [
    ("Bilgisayar", 18500, 12800),
    ("Aksesuar", 380, 220),
    ("Ses Sistemleri", 1250, 800),
    ("Monitör", 5200, 3600),
    ("Ofis Ekipmanı", 1450, 900),
]
# Her ay için bölge sırasıyla beş kategorinin satış adetleri.
VOLUMES = [
    [11, 22, 34, 47, 49, 11, 19, 29, 30, 40, 14, 22, 24, 32, 41, 7, 11, 16, 23, 30],
    [14, 26, 39, 42, 55, 14, 23, 26, 35, 44, 16, 20, 27, 36, 45, 7, 13, 19, 26, 27],
    [18, 31, 35, 48, 62, 17, 21, 29, 39, 49, 15, 23, 31, 40, 39, 9, 15, 22, 23, 30],
    [23, 28, 40, 54, 69, 16, 24, 34, 44, 43, 18, 26, 35, 35, 44, 11, 18, 20, 26, 34],
    [22, 33, 46, 60, 59, 19, 28, 38, 38, 48, 21, 30, 31, 39, 48, 14, 16, 22, 30, 37],
    [26, 38, 52, 53, 66, 23, 32, 33, 43, 53, 25, 26, 35, 44, 53, 13, 19, 26, 33, 32],
]
FIELDS = ["donem", "bolge", "kategori", "adet", "fiyat_tl", "birim_maliyet_tl"]


def generate():
    records = []
    for month, counts in zip(MONTHS, VOLUMES):
        for i, region in enumerate(REGIONS):
            for j, (name, price, cost) in enumerate(PRODUCTS):
                qty = counts[i * len(PRODUCTS) + j]
                records.append([month, region, name, qty, price, cost])
    random.Random(SEED).shuffle(records)
    save(RAW / "satis.csv", FIELDS, records)


if __name__ == "__main__":
    generate()
