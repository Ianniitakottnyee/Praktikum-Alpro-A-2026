angka_list = [10, 20, 30]
try:
    idx = int(input('Masukkan index (0-2): '))
    print(f'Nilai: {angka_list[idx]}')
except ValueError:
    print('Harus berupa angka bulat!')
except IndexError:
    print('Index di luar jangkauan!')
finally:
    print('Selesai.')

print("Program untuk menghitung hasil dari pembagian 2 bilangan dari inputan user.\nMasukkan 2 bilangan")
def inputAngka(bil, tipe='int'):
    while True:
        try:
            nilai = input(bil)
            if tipe == 'int':
                angka = int(nilai)
            elif tipe == 'float':
                angka = float(nilai)
            
            if angka < 1:
                print("Inputan harus berupa bilangan cacah")
                continue
            return angka

        except ValueError:
            print(f'Input tidak valid! Masukkan {tipe}.')

def b1b2(angka1, angka2):
    return angka1 / angka2
while True:
    try:     
        angka1 = inputAngka("Masukkan bilangan pertama: ")
        angka2 = inputAngka("Masukkan bilangan kedua: ")
 
        hasil = b1b2(angka1, angka2)
        print(f"Hasil pembagian bilangan pertama dan kedua: {hasil}")
        break

    except ZeroDivisionError:
        print("Tidak bisa membagi dengan nol!")

print("Selesai!!")