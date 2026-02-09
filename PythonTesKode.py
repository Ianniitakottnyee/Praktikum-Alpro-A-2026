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

def fungsiArgs(*args):
  print("Tipe:", type(args))
  print("Argumen pertama:", args[0])
  print("Argumen kedua:", args[1])
  print("Semua argumen:", args)
fungsiArgs("Angga buah", "Iann dana", "Pacerul multo")

def fungsiKwargs(**kwargs):
  print("kwargs itu " + kwargs["apa"])
fungsiKwargs(itu = "kwargs", apa = "dictionary")

def my_function(username, **details):
  print("Username:", username)
  print("Additional details:")
  for key, value in details.items():
    print(" ", key + ":", value)
my_function("emil123", age = 25, city = "Oslo", hobby = "coding")

def lokalVar():
  x = 300
  def inner():
    print(x)
  inner()
lokalVar()

def fungsiLambda(n):
  return lambda a : a * n
mydoubler = fungsiLambda(2)
mytripler = fungsiLambda(3)
print(mydoubler(11))
print(mytripler(11))

a = 33
b = 200
if b > a:
  print("b lebih besar a")
if a > 0:
  print("a bilangan positif")
if b > 99:
    print("b ")
    print("")