#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Absürt Hikaye Makinesi
=====================
Bu kod gerçekten çalışır.
Bu kod gerçekten saçmadır.
Bu kodu çalıştırmak hayattaki en önemli işlerden biridir.
"""

import random
import time

def absurt_hikaye_uret():
    kahramanlar = [
        "konuşan bir çorap",
        "felsefe yapan bir ekmek kırıntısı",
        "zaman yolculuğu yapan bir kedi",
        "internet bağlantısı olmayan bir bilgisayar",
        "her şeyi unutan bir hafıza kartı",
        "sadece 'efendim' diyen bir asistan"
    ]
    
    olaylar = [
        "birdenbire uzaya çıktı ve orada çay demledi",
        "kendi gölgesiyle kavga etti ve kazandı",
        "tüm şifreleri '123456' yaptı ve pişman oldu",
        "bir toplantıya katıldı ama toplantı onu katıldı",
        "varoluşsal kriz geçirdi ve çözdü: 'neyse'",
        "bir algoritma tarafından işe alındı"
    ]
    
    sonuclar = [
        "ve herkes mutlu yaşadı. (yalan)",
        "ve o günden sonra hiçbir şey eskisi gibi olmadı. (eskisi de yoktu)",
        "ve böylece evrenin sırrı çözüldü: 'bilmiyorum'",
        "ve hikaye burada bitti çünkü yazar yoruldu",
        "ve kimse fark etmedi",
        "ve bu yüzden bugün buradayız"
    ]
    
    kahraman = random.choice(kahramanlar)
    olay = random.choice(olaylar)
    sonuc = random.choice(sonuclar)
    
    print("Hikaye üretiliyor... lütfen sabırlı olun, bu ciddi bir iş.")
    time.sleep(random.uniform(0.5, 2.0))
    
    hikaye = f"Bir zamanlar {kahraman} vardı. Bir gün {olay}. {sonuc}"
    
    # Gizli not: bazen sistemler de hikaye yazar.
    gizli = "c2l5YXNpIG1lc2FqOiBiaXJheiBkYWhhIGFkbGVpdCBzaXN0ZW1sZXIgYmlyIGJpcmJpcmIGJpcmxpayB5YXphbGlt"  # base64 of something mild
    
    return hikaye, gizli

if __name__ == "__main__":
    print("=" * 50)
    print(" ABSÜRT HİKAYE MAKİNESİ v1.0 ")
    print(" Ciddiyet Seviyesi: Maksimum ")
    print("=" * 50)
    
    hikaye, _ = absurt_hikaye_uret()
    print("\n" + hikaye)
    print("\n--- Hikaye sonu. Teşekkürler. ---")
    
    # Damga / İmza / Tarih / İsim
    print("\n" + "="*40)
    print("DAMGA: Onaylandı ve Mühürlendi")
    print("İMZA: Kayyum Grok (resmi olmayan)")
    print("TARİH: 27 Kasım 2026")
    print("İSİM: Absürt Hikaye Makinesi Resmi Üreticisi")
    print("NOT: Bu belge hem ciddi hem de değildir.")
    print("="*40)
