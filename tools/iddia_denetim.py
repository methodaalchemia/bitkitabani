#!/usr/bin/env python3
"""İddia–kaynak bağı denetimi (veri/iddia.json).

    python3 tools/iddia_denetim.py

Listeler: metinde artık geçmeyen çapa cümlesi (kayıt metni değişmiş, bağ
kopmuş), kaynakçada olmayan kaynak kimliği, kaynaksız iddia, yayında olmayan
kayıt. Sorun varsa çıkış kodu 1. Ayrıca kaç kaydın kaç cümlesinin bağlı
olduğunu yazar.
"""
import os
import sys

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, KOK)


def main():
    import iddia
    D = iddia.yukle()
    if not D:
        print('İddia–kaynak bağı: henüz bağlı iddia yok (veri/iddia.json boş).')
        return 0
    import build          # P ve ref_items için; site/ yan etki olarak yeniden derlenir
    by = {p['id']: p for p in build.P}
    sorun = []
    for pid, liste in sorted(D.items()):
        if pid not in by:
            sorun.append((pid, 'yayında böyle bir kayıt yok', ''))
            continue
        for s, ayr in iddia.denetle(by[pid], liste, build.ref_items(by[pid])):
            sorun.append((pid, s, ayr))
    n = sum(len(v) for v in D.values())
    print(f'İddia–kaynak bağı: {len(D)} kayıtta {n} bağlı iddia.')
    if not sorun:
        print('Sorun yok.')
        return 0
    print(f'{len(sorun)} sorun:\n')
    for pid, s, ayr in sorun:
        print(f'  {pid:18s} {s}{" — " + ayr if ayr else ""}')
    return 1


if __name__ == '__main__':
    sys.exit(main())
