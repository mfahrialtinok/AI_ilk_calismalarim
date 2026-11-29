from banka_class import banka

hesap1 = banka("MFAltinok", 0)

while True:
    try:
        girdi = input("MFBank'a hoşgeldiniz. Para çekmek için C, para yatırmak için Y, bakiye sorgulama için B yazınız..: ").upper()
        
        if girdi == "Y":
            hesap1.para_yatir()
        
        elif girdi == "C":
            hesap1.para_cek()

        elif girdi == "B":
            hesap1.bakiye_sorgula()

        else:
            print("Hatalı seçim lütfen tekrar giriş yapın.")
            continue

        islem = input("Başka bir işlem yapmak ister misiniz?(E,H)..: ")
        if islem == "H":
            print("Yine bekleriz!")
            break

    except(ValueError):
        print("Lütfen tutar olarak sadece sayı giriniz.")
