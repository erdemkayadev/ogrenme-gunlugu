# Gün 2 · Program 1: Perde ölçüsünden m² ve fiyat hesabı
# Fiyatlar ÖRNEKTİR, kendi fiyat listenle değiştir.

M2_FIYATLARI = {  # perde türü -> 1 m² fiyatı (TL)
    "stor": 250,
    "zebra": 600,
}
MIN_M2 = 1.0  # 1 m²'den küçük perde 1 m² sayılır (örnek kural)


def alan_hesapla(en_cm, boy_cm):
    """Santimetre ölçüyü metrekareye çevirir."""
    return (en_cm / 100) * (boy_cm / 100)


def fiyat_hesapla(tur, en_cm, boy_cm):
    """Tek bir perdenin fiyatını hesaplar."""
    alan = alan_hesapla(en_cm, boy_cm)
    if alan < MIN_M2:
        alan = MIN_M2
    return alan * M2_FIYATLARI[tur]


siparis = [
    {"oda": "Salon", "tur": "zebra", "en": 240, "boy": 260},
    {"oda": "Mutfak", "tur": "stor", "en": 90, "boy": 100},
    {"oda": "Yatak odası", "tur": "stor", "en": 180, "boy": 250},
]

if __name__ == "__main__":
    toplam = 0
    for perde in siparis:
        tutar = fiyat_hesapla(perde["tur"], perde["en"], perde["boy"])
        toplam = toplam + tutar
        print(f"{perde['oda']}: {perde['tur']} {perde['en']}x{perde['boy']} cm = {tutar:.2f} TL")
    print(f"TOPLAM: {toplam:.2f} TL")
