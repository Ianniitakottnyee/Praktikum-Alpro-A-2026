#contoh kelas
class Kelas:
  y = 2 #properti
ian = Kelas() #objek
print(ian.y)

class Kosong:
  pass

class TIA:
  def __init__(self, namapanjang, panggilan, umur = 19):
    self.namapanjang = namapanjang
    self.panggilan = panggilan
    self.umur = umur

  def sapa(self): #method
    print(f"Halo, namaku {m1.namapanjang},", end= "")

m1 = TIA("Ferdy Apriliansyah", "Iann")

m1.sapa()
print(f" nama panggilanku adalah {m1.panggilan}!")
print(f"umurku sekarang adalah {m1.umur} tahun.")