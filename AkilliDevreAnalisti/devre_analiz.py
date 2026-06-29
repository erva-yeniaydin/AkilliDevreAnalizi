# -*- coding: utf-8 -*-
"""
devre_analiz.py
----------------
Akilli Devre Analisti projesi icin ortak yardimci modul.

Bu dosya iki sey yapar:
1) Modelin tanidigi her sinif (devre elemani) icin Turkce isim ve
   "ne ise yarar" aciklamasi tutar.
2) Bir karede tespit edilen elemanlarin SAYIMINA bakarak (basit kural
   tabanli mantikla) devrenin ne ise yaradigini tahmin eder.

foto.py ve kamera.py bu modulu import ederek kullanir, boylece
aciklama metinlerini veya kurallari TEK YERDEN guncelleyebilirsin.
"""

from collections import Counter

# ---------------------------------------------------------------------------
# 1) ELEMAN ACIKLAMALARI
# ---------------------------------------------------------------------------
# Anahtar: model.names icindeki sinif adi (kucuk harf, oldugu gibi)
# Deger : (Turkce Ad, Aciklama)
#
# NOT: "bottom" ve "contactor" siniflari veri setinde cok az ornekle
# (sirasiyla 45 ve 2 etiket) ve gercek bir devre elemani ismi tasimadan
# kalmis. Talebin uzerine bunlara dokunmadik, sadece notu ekledik.
ELEMAN_BILGISI = {
    "lcd": (
        "LCD Ekran",
        "Devrenin urettigi veriyi (sayi, yazi, sensor degeri vb.) "
        "goz ile okunabilir hale getirir."
    ),
    "ardunio": (
        "Arduino",
        "Devrenin 'beyni' olan mikrodenetleyici karti. Yazilan kodu "
        "calistirir, sensorlerden veri okur ve diger elemanlari "
        "(LED, motor, ekran vb.) kontrol eder."
    ),
    "battery": (
        "Pil / Batarya",
        "Devreye enerjiyi (gerilimi) saglayan kaynaktir. Devredeki "
        "akimin dolasmasi icin gereken elektriksel gucu uretir."
    ),
    "bottom": (
        "Buton (Push Button)",
        "Devredeki akimi elle acip kapatmaya yarayan basmali anahtardir. "
        "Not: veri setinde 'button' kelimesi yanlislikla 'bottom' olarak "
        "yazilmis, ama bu sinif gercekte buton/push-button elemanini temsil eder."
    ),
    "breadboard": (
        "Breadboard (Deney Tahtasi)",
        "Lehimsiz olarak devre elemanlarini birbirine baglamaya "
        "yarayan delikli plakadir. Ic kisimdaki metal seritler, "
        "ayni siradaki delikleri elektriksel olarak birbirine baglar."
    ),
    "capacitor": (
        "Kondansator",
        "Elektrik yukunu gecici olarak depolayan ve gerektiginde "
        "geri veren elemandir. Genelde gerilimdeki ani dalgalanmalari "
        "(gurultuyu) yumusatmak veya enerji depolamak icin kullanilir."
    ),
    "contactor": (
        "Kontaktor (tanimsiz/az ornekli)",
        "Normalde yuksek akimli devrelerde uzaktan acma-kapama "
        "yapan bir rOle turudur, fakat veri setinde sadece 2 ornekle "
        "etiketlendigi icin model bunu guvenilir tanimayabilir."
    ),
    "led": (
        "LED (Isik Yayan Diyot)",
        "Uzerinden akim gectiginde isik yayan yari iletken elemandir. "
        "Devrede gosterge lambasi veya aydinlatma amaciyla kullanilir."
    ),
    "potansiyometre": (
        "Potansiyometre",
        "Elle ayarlanabilen degisken direnctir. Devredeki akim/gerilim "
        "miktarini -ornegin bir LED'in parlakligini veya bir sesin "
        "seviyesini- ayarlamak icin kullanilir."
    ),
    "resistor": (
        "Direnc",
        "Devredeki akimi sinirlayan elemandir. Ozellikle LED gibi "
        "hassas elemanlarin fazla akimdan zarar gormesini onler."
    ),
    "wires": (
        "Baglanti Kablolari",
        "Devre elemanlarini birbirine elektriksel olarak baglar; "
        "akimin bir elemandan otekine akmasini saglar."
    ),
    "transistor": (
        "Transistor",
        "Devredeki akimi yukseltmek veya bir anahtar gibi acip "
        "kapatmak icin kullanilan yari iletken elemandir. Genelde "
        "kucuk bir sinyal ile daha buyuk bir akimi kontrol eder."
    ),
}


def eleman_bilgisi_getir(sinif_adi: str):
    """Verilen sinif adi icin (Turkce Ad, Aciklama) tuple'i dondurur.
    Sozlukte olmayan bir sinif gelirse genel bir mesaj doner."""
    key = sinif_adi.strip().lower()
    return ELEMAN_BILGISI.get(
        key,
        (sinif_adi, "Bu eleman icin henuz bir aciklama tanimlanmamis.")
    )


# ---------------------------------------------------------------------------
# 2) SAYIM BAZLI DEVRE TIPI TAHMINI
# ---------------------------------------------------------------------------
# Bu fonksiyon GERCEK bir baglanti (topoloji) analizi YAPMAZ.
# Sadece o karede hangi siniflardan kac adet bulunduguna bakar ve
# basit, ezbere kurallarla (if/else) en olasi basit breadboard
# devresini tahmin etmeye calisir. Ödevlik / basit devreler icin
# yeterlidir, ama kesin dogru garanti etmez.
#
# Kurallari kendi projendeki devrelere gore kolayca genisletebilirsin.

def devre_tipi_tahmin_et(sinif_sayimlari: Counter) -> str:
    """sinif_sayimlari: {'battery': 1, 'led': 1, 'resistor': 1, ...}
    Donus: Tahmin edilen devre aciklamasi (string)."""

    var = lambda ad: sinif_sayimlari.get(ad, 0) > 0
    sayi = lambda ad: sinif_sayimlari.get(ad, 0)

    # --- Kural 1: Potansiyometre ile parlaklik/seviye ayari ---
    if var("battery") and var("led") and var("potansiyometre"):
        return (
            "Tahmini Devre: Parlaklik Ayarli LED Devresi\n"
            "  -> Pil, LED'i besliyor; potansiyometre ise LED'e giden "
            "akimi degistirerek parlakligini ayarliyor olabilir."
        )

    # --- Kural 2: Anahtarli LED devresi (contactor = anahtar/role gibi dusunuldu) ---
    if var("battery") and var("led") and var("contactor"):
        return (
            "Tahmini Devre: Anahtarli LED Devresi\n"
            "  -> Pil, LED'i besliyor; devredeki anahtar/role elemani "
            "LED'in ne zaman yanip sonecegini kontrol ediyor olabilir."
        )

    # --- Kural 3: Klasik LED yakma devresi (pil + direnc + led) ---
    if var("battery") and var("led") and var("resistor"):
        return (
            "Tahmini Devre: LED Yakma Devresi\n"
            "  -> Pil enerjiyi sagliyor, direnc LED'e giden akimi "
            "sinirlandirarak LED'in yanmasini guvenli hale getiriyor."
        )

    # --- Kural 4: Direnc bolucu (voltage divider) - en az 2 direnc + pil ---
    if var("battery") and sayi("resistor") >= 2:
        return (
            "Tahmini Devre: Direnc Bolucu (Voltage Divider)\n"
            "  -> Seri baglanan iki ya da daha fazla direnc, pilin "
            "gerilimini daha kucuk parcalara bolerek araliklarinda "
            "farkli bir gerilim degeri olusturuyor olabilir."
        )

    # --- Kural 5: Arduino tabanli bir devre ---
    if var("ardunio"):
        ek = []
        if var("led"):
            ek.append("LED'leri yakip sondurme")
        if var("lcd"):
            ek.append("LCD ekrana veri yazdirma")
        if var("potansiyometre"):
            ek.append("potansiyometre ile analog deger okuma")
        if ek:
            return (
                "Tahmini Devre: Arduino Tabanli Devre\n"
                f"  -> Arduino, muhtemelen {', '.join(ek)} gibi "
                "islerden birini yapacak sekilde programlanmis olabilir."
            )
        return (
            "Tahmini Devre: Arduino Tabanli Devre\n"
            "  -> Arduino karti tespit edildi, fakat birlikte calistigi "
            "baska bir eleman net olarak gorulemedi."
        )

    # --- Kural 6: Sadece pil + kondansator ---
    if var("battery") and var("capacitor") and not var("led") and not var("resistor"):
        return (
            "Tahmini Devre: Enerji Depolama / Filtreleme Devresi\n"
            "  -> Kondansator, pilden gelen gerilimi depoluyor veya "
            "gerilimdeki dalgalanmalari yumusatiyor olabilir."
        )

    # --- Hicbir kurala uymadi ---
    return (
        "Tahmini Devre: Net bir devre tipi belirlenemedi.\n"
        "  -> Tespit edilen elemanlarin kombinasyonu taninan basit "
        "devre kaliplarindan (LED yakma, direnc bolucu, vb.) birine "
        "uymuyor. Daha fazla devre kuralini devre_analiz.py icine "
        "ekleyerek bu listeyi genisletebilirsin."
    )


def sonuclari_yazdir(results, model_names: dict):
    """Bir YOLO 'results[0]' nesnesini alir; tespit edilen elemanlarin
    Turkce aciklamasini ve tahmini devre tipini konsola yazdirir."""

    sinif_sayimlari = Counter()
    for kutu in results.boxes:
        sinif_id = int(kutu.cls[0])
        sinif_adi = model_names[sinif_id]
        sinif_sayimlari[sinif_adi] += 1

    print("\n" + "=" * 50)
    print("TESPIT EDILEN DEVRE ELEMANLARI")
    print("=" * 50)

    if not sinif_sayimlari:
        print("Karede hicbir devre elemani tespit edilemedi.")
        print("=" * 50 + "\n")
        return

    for sinif_adi, adet in sinif_sayimlari.items():
        turkce_ad, aciklama = eleman_bilgisi_getir(sinif_adi)
        print(f"- {turkce_ad} x{adet}")
        print(f"    Gorevi: {aciklama}")

    print("-" * 50)
    print(devre_tipi_tahmin_et(sinif_sayimlari))
    print("=" * 50 + "\n")