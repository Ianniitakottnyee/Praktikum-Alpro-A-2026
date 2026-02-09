#Python If Statement
a = 33
b = 200
if b > a:
  print("b lebih besar dari a")
if a > 0:
  print("a bilangan positif")
if b > 99:
    print("b ")
    print("")

#Python Elif Statement
c = 33
d = 33
if c > d:
  print("c lebih besar dari d")
elif c == d:
  print("c dan d setara")

score = 75
if score >= 90:
  print("Grade: A")
elif score >= 80:
  print("Grade: B")
elif score >= 70:
  print("Grade: C")
elif score >= 60:
  print("Grade: D")

#Python Else Statement
e = 200
f = 33
if f > e:
  print("f lebih besar dari e")
elif f == e:
  print("f dan e setara")
else:
  print("e lebih besar dari f")

#Short Hand If
g = 5
h = 2
if g > h: print("g lebih besar dari h")

i = 2
j = 330
print("I") if i > j else print("J")

k = 330
l = 33
print("K") if k > l else print("=") if k == l else print("L")

#Python Logical Operators
m = 200
n = 33
o = 500
if m > n and o > m:
  print("True")

#Nested If Statements
p = 80
if p > 75:
  print("nilai lebih dari kkm,")
  if p > 90:
    print("dan juga tinggi")
  else:
    print("tapi standar")

#Python Pass Statement
age = 16
if age < 18:
  pass # TODO: Add underage logic later
else:
  print("Access granted")
'''
The pass statement is useful in several situations:
1. buat kode tapi blum buat logikanya
2. ketika sebuah pernyataan diperlukan secara syntax tapi tidak perlu tindakan apapun
3. sebagai penanda untuk kode masadepan saat pengembangan
4. dalam fungsi atau kelas kosong yang kamu rencanakan nanti
'''
value = 50

if value < 0:
  print("Negative value")
elif value == 0:
  pass # Zero case - no action needed
else:
  print("Positive value")

def calculate_discount(price):
  pass # TODO: Implement discount logic
# Function exists but doesn't do anything yet