# Gün 2 · Program 3: İşleri durumlarına göre sayar
# İşler UYDURMA örnektir.

isler = [
    {"no": 1, "baslik": "Ölçü randevusu - Çankaya", "durum": "Tamamlandı"},
    {"no": 2, "baslik": "Stor perde teklifi hazırla", "durum": "Devam ediyor"},
    {"no": 3, "baslik": "İhale dokümanını indir", "durum": "Başlamadı"},
    {"no": 4, "baslik": "Montaj - Etimesgut", "durum": "Tamamlandı"},
    {"no": 5, "baslik": "Fatura kes", "durum": "Başlamadı"},
]


def durum_say(liste):
    """Her durumdan kaç iş olduğunu sözlük olarak döndürür."""
    sayac = {}
    for kayit in liste:
        durum = kayit["durum"]
        if durum in sayac:
            sayac[durum] = sayac[durum] + 1
        else:
            sayac[durum] = 1
    return sayac


if __name__ == "__main__":
    sayac = durum_say(isler)
    for durum, adet in sayac.items():
        print(f"{durum}: {adet}")
    tamam = sayac.get("Tamamlandı", 0)
    oran = tamam / len(isler) * 100
    print(f"Tamamlanma: %{oran:.0f}")
