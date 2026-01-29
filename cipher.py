def sezar_sifreleme(metin, kaydirma_miktari):
    sifreli_metin = ""
    for harf in metin:
        if harf.isalpha():
            baslangic = 65 if harf.isupper() else 97
            # Modüler Aritmetik Formülü: f(x) = (x + k) mod 26
            yeni_harf_kodu = (ord(harf) - baslangic + kaydirma_miktari) % 26 + baslangic
            sifreli_metin += chr(yeni_harf_kodu)
        else:
            sifreli_metin += harf
    return sifreli_metin

print("--- Yeşim Aslan | Caesar Cipher Tool ---")
mesaj = input("Şifrelenecek mesajı girin: ")
anahtar = int(input("Anahtar (Kaydırma Sayısı): "))

sifreli_hali = sezar_sifreleme(mesaj, anahtar)
print(f"\nSonuç: {sifreli_hali}")
