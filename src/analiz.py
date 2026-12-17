"""Excel paneli için bağımsız ciro, adet ve brüt kâr hesapları."""

from dosyalar import RAW, CLEAN, OUT, save, read, report
from veri_uret import MONTHS, REGIONS, PRODUCTS, FIELDS

CATEGORIES = [p[0] for p in PRODUCTS]
KEYS = ["adet", "ciro_tl", "maliyet_tl", "brut_kar_tl"]
METRICS = KEYS + ["marj_yuzde"]


def total(rows):
    sums = [sum(r[k] for r in rows) for k in KEYS]
    return sums + [round(100 * sums[3] / sums[1], 4) if sums[1] else None]


def main():
    rows = read(RAW / "satis.csv")
    for r in rows:
        for key in FIELDS[3:]:
            r[key] = int(r[key])
        r["ciro_tl"] = r["adet"] * r["fiyat_tl"]
        r["maliyet_tl"] = r["adet"] * r["birim_maliyet_tl"]
        r["brut_kar_tl"] = r["ciro_tl"] - r["maliyet_tl"]
    rows.sort(
        key=lambda r: (
            MONTHS.index(r["donem"]),
            REGIONS.index(r["bolge"]),
            CATEGORIES.index(r["kategori"]),
        )
    )
    fields = FIELDS + KEYS[1:]
    save(CLEAN / "satis_detay.csv", fields, [[r[k] for k in fields] for r in rows])
    for key, labels in [("donem", MONTHS), ("kategori", CATEGORIES)]:
        groups = []
        for region in ["Tümü", *REGIONS]:
            subset = [r for r in rows if region == "Tümü" or r["bolge"] == region]
            for label in labels:
                groups.append(
                    [region, label, *total([r for r in subset if r[key] == label])]
                )
        save(OUT / f"{key}.csv", ["bolge", key, *METRICS], groups)
    save(
        OUT / "bolge.csv",
        ["bolge", *METRICS],
        [[b, *total([r for r in rows if r["bolge"] == b])] for b in REGIONS],
    )
    report(dict(zip(METRICS, total(rows))))


if __name__ == "__main__":
    main()
