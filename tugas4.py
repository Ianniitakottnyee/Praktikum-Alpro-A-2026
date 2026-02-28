print("=== Pendaftaran Peserta ===")

class NamaError(Exception):
    pass
class UmurError(Exception):
    pass


def inputNama():
    while True:
        try:
            nama = input("Masukkan nama lengkap: ").strip()
            
            if len(nama) < 3:
                raise NamaError("Nama minimal 3 karakter!")
            
            return nama
        
        except NamaError as e:
            print(f"Error Nama: {e}")


def inputUmur():
    while True:
        try:
            umur = int(input("Masukkan umur: "))
            
            if umur < 17 or umur > 60:
                raise UmurError("Umur harus antara 17 sampai 60 tahun!")
            
            return umur
        
        except ValueError:
            print("Error: Umur harus berupa angka!")
        
        except UmurError as e:
            print(f"Error Umur: {e}")


def inputEmail():
    while True:
        email = input("Masukkan email: ").strip()
        
        if "@" not in email:
            print("Error Email: Email harus memiliki karakter '@'!")
            continue
        
        return email


def inputNomor():
    while True:
        nohp = input("Masukkan No HP: ").strip()
        
        if not nohp.isdigit():
            print("Error No HP: Harus berupa angka!")
            continue
        
        if len(nohp) < 10 or len(nohp) > 13:
            print("Error No HP: Harus 10-13 digit!")
            continue
        
        return nohp


try:
    nama = inputNama()
    umur = inputUmur()
    email = inputEmail()
    nohp = inputNomor()

    print("\n=== Ringkasan Pendaftaran ===")
    print(f"Nama  : {nama}")
    print(f"Umur  : {umur}")
    print(f"Email : {email}")
    print(f"No HP : {nohp}")

finally:
    print("\nProses input selesai.")