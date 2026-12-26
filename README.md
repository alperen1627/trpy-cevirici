# trpy-cevirici

Orijinal Python komutlarını **engellemeden** Türkçe ve Python söz dizimini aynı `.py` dosyasında birlikte yazıp çalıştırmanı sağlayan hafif çevirici kütüphane.

## Kurulum

```bash
pip install trpy-cevirici
```

## VS Code Run Butonu / Düz `python dosya.py` ile Çalıştırma (v1.1.0)

`pip install trpy-cevirici` kurulduktan sonra dosyanın **en üstüne** tek satır eklemen yeterli:

```python
# coding: trpy
q1 = input("Lütfen çevirmek istediğiniz metni giriniz: ")

eğer (q1 == "merhaba"):
    yazdır("Merhaba! Nasılsınız?")
else:
    print("Üzgünüm, bu metni çeviremiyorum.")
```

Bu satır sayesinde ekstra komut ya da `calistir("""...""")` olmadan doğrudan `python dosya.py` ve VS Code **Run** butonuyla çalışır.

## Kütüphane Olarak Kullanım

```python
import trpy_cevirici

kod = """
eğer True:
    liste1 = liste([1, 2, 3])
    liste1.ekle(4)
    print("Python print:", len(liste1))
    yazdır("Türkçe yazdır:", uzunluk(liste1))
"""

# 1) Standart Python koduna çevir
py_kodu = trpy_cevirici.cevir(kod)
print(py_kodu)

# 2) Doğrudan çalıştır
trpy_cevirici.calistir(kod)
```

## `import` Kancası (Türkçe + Python `.py` modüllerini direkt içe aktar)

```python
import trpy_cevirici
trpy_cevirici.etkinlestir()

import benim_turkce_modulum  # içinde hem if/print hem eğer/yazdır olabilir
```

## Komut Satırı Kullanımı

```bash
# Karışık Türkçe + Python dosyasını çalıştır
trpy-cevirici dosya.py

# Standart Python'a çevirip ekrana yaz
trpy-cevirici --cevir dosya.py

# Standart Python'a çevirip yeni dosyaya kaydet
trpy-cevirici --cevir dosya.py cikis.py

# Tek satır çalıştır
trpy-cevirici -c "for i in aralık(3): print(i)"

# Etkileşimli terminal (REPL)
trpy-cevirici
```

## Desteklenen Türkçe Anahtar Kelimeler ve Yerleşikler

- **Kontrol & Yapı:** `eğer`, `değilse_eğer`, `değilse`, `her`, `içinde`, `iken`, `işlev`, `ver`, `sınıf`, `dur`, `devam`, `geç`, `ve`, `veya`, `değil`, `doğru`, `yanlış`, `hiç`, `aynı`, `içe_aktar`, `den`, `olarak`, `dene`, `hata_olursa`, `sonunda`, `fırlat`, `ile`, `küresel`, `sil`, `üret`, `doğrula`, `anonim`, `eşzamansız`, `bekle`
- **Yerleşikler:** `yazdır`, `sor`, `uzunluk`, `aralık`, `tamsayı`, `ondalık`, `metin`, `liste`, `sözlük`, `küme`, `demet`, `mantık`, `toplam`, `en_büyük`, `en_küçük`, `sırala`, `ters`, `mutlak`, `yuvarla`, `tür`, `aç`, `numarala`, `eşle`
- **Metotlar:** `.ekle`, `.çıkar`, `.at`, `.sırala`, `.büyük_harf`, `.küçük_harf`, `.böl`, `.birleştir`, `.değiştir`, `.anahtarlar`, `.değerler`, `.öğeler`, `.oku`, `.yazdır`

Tüm orijinal Python anahtar kelimeleri ve yerleşik fonksiyonları olduğu gibi çalışmaya devam eder.
