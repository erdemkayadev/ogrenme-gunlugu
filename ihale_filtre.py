# Gün 2 · Program 2: Son başvuru tarihi geçmemiş ihaleleri listeler
# İhaleler UYDURMA örnektir, gerçek kayıt değildir.

from datetime import date

ACIL_GUN = 3  # 3 gün veya daha az kaldıysa "ACİL" yazılır

ihaleler = [
    {"ikn": "2026/100001", "konu": "Okul perdeleri alımı", "son_tarih": "2026-11-20"},
    {"ikn": "2026/100002", "konu": "Hastane stor perde alımı", "son_tarih": "2026-12-03"},
    {"ikn": "2026/100003", "konu": "Belediye web yazılımı", "son_tarih": "2026-12-15"},
    {"ikn": "2026/100004", "konu": "Kütüphane zebra perde", "son_tarih": "2026-11-26"},
]


def kalan_gun(son_tarih_metni, bugun):
    """'2026-12-03' gibi bir tarihe bugünden kaç gün kaldığını verir."""
    son_tarih = date.fromisoformat(son_tarih_metni)
    return (son_tarih - bugun).days


def acik_ihaleler(liste, bugun):
    """Son tarihi geçmemiş ihaleleri yeni bir listede döndürür."""
    acik = []
    for ihale in liste:
        if kalan_gun(ihale["son_tarih"], bugun) >= 0:
            acik.append(ihale)
    return acik


if __name__ == "__main__":
    bugun = date.today()
    acik = acik_ihaleler(ihaleler, bugun)
    print(f"Bugün: {bugun} | Açık ihale: {len(acik)} / {len(ihaleler)}")
    for ihale in acik:
        gun = kalan_gun(ihale["son_tarih"], bugun)
        if gun <= ACIL_GUN:
            etiket = "ACİL"
        else:
            etiket = ""
        print(f"{ihale['ikn']} | {ihale['konu']} | {gun} gün kaldı {etiket}")
