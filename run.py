"""python run.py mevcut CSV dosyalarını işler.
python run.py --demo örnek CSV dosyalarını yeniden yazar ve sonuçları doğrular.
Excel dosyası bağımsız bir çalışma kitabıdır. Bu komut CSV ve JSON çıktılarını yeniler.
"""

import argparse
import csv
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
CLEAN = ROOT / "data" / "processed"
OUT = ROOT / "outputs"


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def run_script(name):
    subprocess.run([sys.executable, "-B", str(ROOT / "src" / name)], check=True)


def verify():
    stats = json.loads((OUT / "ozet.json").read_text(encoding="utf-8"))
    assert stats["ciro_tl"] == 14621720 and stats["brut_kar_tl"] == 4688740
    assert stats["adet"] == 3708 and stats["marj_yuzde"] == 32.067
    assert len(read(CLEAN / "satis_detay.csv")) == 120
    for name in ("donem", "kategori"):
        groups = read(OUT / f"{name}.csv")
        for r in read(OUT / "bolge.csv"):
            selected = [g for g in groups if g["bolge"] == r["bolge"]]
            for key in ("ciro_tl", "brut_kar_tl", "adet"):
                assert sum(int(g[key]) for g in selected) == int(r[key])
    print("Örnek verinin doğrulaması tamamlandı.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--demo", action="store_true", help="Ham örnek dosyalarını yeniden oluştur"
    )
    args = parser.parse_args()
    if args.demo:
        run_script("veri_uret.py")
    run_script("analiz.py")
    if args.demo:
        verify()
