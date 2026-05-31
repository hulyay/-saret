import random
import time

def ana_menu():
    while True:
        print("\n--- KADİM BİLGELİK VE KARAR ASİSTANI ---")
        print("1 - Kadim Bilgelik (Kuran'dan Ayet Kurası)")
        print("2 - Pratik Karar (Zar At)")
        print("3 - Çıkış")
        
        secim = input("\nLütfen bir işlem seçin (1-3): ")
        
        if secim == "1":
            kuran_kurasi()
        elif secim == "2":
            zar_at()
        elif secim == "3":
            print("\nHuzurlu günler dilerim...")
            break
        else:
            print("\nGeçersiz seçim, lütfen tekrar deneyin.")

def kuran_kurasi():
    print("\n🔮 Kalbinizdeki niyete odaklanın... ")
    soru = input("İçinizi sıkan durumu yazın (Boş bırakabilirsiniz): ")
    
    print("\nKura çekiliyor...")
    time.sleep(1)
    
    rastgele_ayet = random.randint(1, 6236)
    
    print("\n=========================================")
    print(f"✨ Sizin için çıkan ayet numarası: {rastgele_ayet} / 6236")
    if soru:
        print(f"Odağınız: '{soru}'")
    print("=========================================")
    input("\nAna menüye dönmek için Enter'a basın...")

def zar_at():
    print("\n🎲 Zar atılıyor...")
    time.sleep(1)
    zar = random.randint(1, 6)
    print(f"\n[ 🎲 Çıkan Sonuç: {zar} ]")
    input("\nAna menüye dönmek için Enter'a basın...")

ana_menu()
