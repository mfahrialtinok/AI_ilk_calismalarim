class Arac:
    def __init__(self, marka, model, yil):
        self.marka = marka
        self.model = model
        self.yil = yil

    def bilgi_ver(self):
        print(f"Marka: {self.marka}, Model: {self.model}, Yıl: {self.yil}")