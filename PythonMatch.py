#The Python Match Statement
'''
syntaxnya
match expression:
  case x:
    code block
  case y:
    code block
  case z:
    code block
'''
day = 4
match day:
  case 6:
    print("Hari ini hari Sabtu")
  case 7:
    print("Hari ini hari Minggu")
  case _:
    print("besok ajh")

day = 4
match day:
  case 1 | 2 | 3 | 4 | 5:
    print("coolyeah")
  case 6 | 7:
    print("Horee libur")

month = 5
day = 4
match day:
  case 1 | 2 | 3 | 4 | 5 if month == 4:
    print("hari coolyeah bulan April")
  case 1 | 2 | 3 | 4 | 5 if month == 5:
    print("hari coolyeah bulan Mei")
  case _:
    print("ga nyambung")