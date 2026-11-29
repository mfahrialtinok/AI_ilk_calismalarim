class banka:
    def __init__(self, hesap_sahibi, bakiye):
        self.hesap_sahibi = hesap_sahibi
        self.bakiye = bakiye

    def bakiye_sorgula(self):
        print(f"{self.hesap_sahibi} adlı kullanıcının bakiyesi: {self.bakiye} TL")

    def para_yatir(self):
        miktar1 = int(input(f"Ne kadar para yatırmak istiyorsunuz? (TL): "))
        if miktar1 <= 0:
            print(f"{miktar1} TL geçerli bir ifade değil. Bakiyeniz değişmedi. Bakiyeniz {self.bakiye} TL.")

        else:
            self.bakiye += miktar1
            print(f"{miktar1} TL yatırıldı. Yeni bakiye: {self.bakiye} TL")

    def para_cek(self):
        miktar2 = int(input("Ne kadar para çekmek istiyorsunuz? (TL): "))
        if miktar2 <= 0:
            print(f"{miktar2} TL geçerli bir ifade değil. Bakiyeniz değişmedi. Bakiyeniz {self.bakiye} TL.")
        
        else:    
            if self.bakiye < miktar2:
                print("Yetersiz bakiye!")
            else:
                self.bakiye -= miktar2
                print(f"{miktar2} TL çekildi. Yeni bakiye: {self.bakiye} TL")