class Tumbuhan:
    def __init__ (self, nama, batang, tinggi):
        self.nama = nama
        self.batang = batang
        self.tinggi = tinggi

    def namaTumbuhan(self):
        print(f"Ini adalah pohon {self.nama}")

    def ubahTinggi(self, tinggibaru):
        self.tinggi = tinggibaru

tumbuhan1 = Tumbuhan("Mangga", "berkambium", 4)
tumbuhan2 = Tumbuhan("pepaya", "tidak berkambium", 1.5)
tumbuhan3 = Tumbuhan("kelapa", "tidak berkambium", 7)

tumbuhan1.namaTumbuhan()
tumbuhan2.namaTumbuhan()
tumbuhan3.namaTumbuhan()

tumbuhan2.ubahTinggi(9)
print(f"Tinggi pohon {tumbuhan2.nama} sekarang {tumbuhan2.tinggi} meter")