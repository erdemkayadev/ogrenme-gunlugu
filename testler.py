# Gün 2 · Testler: 3 programın fonksiyonları beklendiği gibi mi çalışıyor?
# Çalıştır: python testler.py  (sorun yoksa en altta "Tüm testler geçti." yazar)

from datetime import date

from perde_fiyat import alan_hesapla, fiyat_hesapla
from ihale_filtre import ihaleler, kalan_gun, acik_ihaleler
from is_sayaci import isler, durum_say

# Program 1: perde
assert alan_hesapla(100, 100) == 1.0
assert fiyat_hesapla("stor", 180, 250) == 2025.0  # 1,8 x 2,5 = 4,5 m² x 450 TL
assert fiyat_hesapla("stor", 90, 100) == 450.0, "1 m²'den küçük perde 1 m² sayılmalı"

# Program 2: ihale (bugünü sabitliyoruz ki test her gün aynı sonucu versin)
bugun = date(2026, 11, 26)
assert kalan_gun("2026-12-03", bugun) == 7
assert kalan_gun("2026-11-26", bugun) == 0
assert len(acik_ihaleler(ihaleler, bugun)) == 3, "Son günü bugün olan ihale açık sayılmalı"

# Program 3: iş sayacı
assert durum_say(isler) == {"Tamamlandı": 2, "Devam ediyor": 1, "Başlamadı": 2}
assert durum_say([]) == {}

print("Tüm testler geçti.")
