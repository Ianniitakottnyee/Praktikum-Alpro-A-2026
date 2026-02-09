#Python Functions
def belajarFungsi():
  print("Mari kita belajar cara menggunakan Fungsi di Python!")

belajarFungsi()

def definisiFungsi():
  return "Fungsi adalah blok kode yang hanya akan dijalankan jika dipanggil"
pesan = definisiFungsi()
print(pesan)

def fungsiReturn():
  return "gunakan Return untuk keluaran secara langsung"
print(fungsiReturn())

def fungsiPass():
  pass

#Python Function Arguments
def fungsiArgumen(nama):
  print("muhammad " + nama)
fungsiArgumen("Rafi")
fungsiArgumen("Iqbal")
fungsiArgumen("Devin")

def parametervsargumen(para): # para adalah parameter
  print("Parameter dan", para)
parametervsargumen("Argumen") # "Argumen" adalah argumen

def duaParameter(satu, dua):
  print(satu + " " + dua)
duaParameter("harus input", "dua parameter")

def parameterDefault(name = "teman!"):
  print("Halo", name)
parameterDefault("Pacerul")
parameterDefault("Gamaa")
parameterDefault()
parameterDefault("Zaki")

def keyArgumen(peliharaan, namanya):
  print("ini adalah", namanya)
  print(peliharaan + " ku tersayang")
keyArgumen(peliharaan = "kucing", namanya = "Kitty")

#Python *args and **kwargs
def fungsiArgs(*args):
  print("Tipe:", type(args))
  print("Pertama:", args[0])
  print("Kedua:", args[1])
  print("Semuanya:", args)
fungsiArgs("Angga buah", "Iann dana", "Pacerul multo")

def contohArgs(*numbers):
  total = 0
  for angka in numbers:
    total += angka
  return total
print(contohArgs(1, 20, 300))
print(contohArgs(10, 22, 37, 40))
print(contohArgs(5))

def fungsiKwargs(**kwargs):
  print("kwargs itu " + kwargs["apa"])
fungsiKwargs(itu = "kwargs", apa = "dictionary")

def contohKwargs(username, **details):
  print("Username:", username)
  print("Additional details:")
  for key, value in details.items():
    print(" ", key + ":", value)
contohKwargs("Ianniitakottnyee", Umur = 19, AsalKota = "Kerinci", hobi = "jalan-jalan")

#Python Scope
def lokalVar():
  x = "Variabel lokal"
  def inner():
    print(x)
  inner()
lokalVar()

def globalVar():
  global y
  y = "Variabel global"
globalVar()
print(y)

#Python Decorators
def dekorasi(func):
  def dekor():
    return func().upper()
  return dekor
@dekorasi
def contohDekorasi():
  return "Jadi huruf besar semua"
print(contohDekorasi())

#Python Lambda
x = lambda a : a + 10
print(x(5))

def fungsiLambda(n):
  return lambda a : a * n
mydoubler = fungsiLambda(2)
mytripler = fungsiLambda(3)
print(mydoubler(11))
print(mytripler(11))

#Python Recursion
def countdown(n):
  if n <= 0:
    print("Done!")
  else:
    print(n)
    countdown(n - 1)
countdown(5)

#Python Generators
def my_generator():
  yield 1
  yield 2
  yield 3
for value in my_generator():
  print(value)