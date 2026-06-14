# 1 - biodata generator
# nama = input("nama lu sape ?")
# umur = int(input("umur lu brp ?"))
# tinggi_badan = float(input("tinggi brp ?"))

# print("=== BIODATA ===")
# print("Nama :", nama)
# print("Umur :", umur) 
# print("Tinggi Badan :", tinggi_badan) 

# 2 - sistem penilaian
# nilai = int(input("masukin nilai lu: "))
# if nilai >= 90:
#   print("Grade A")
#   print("Lulus")
# elif nilai >= 80:
#   print("Grade B")
#   print("Lulus")
# elif nilai >= 70:
#   print("Grade C")
#   print("Tidak Lulus")
# elif nilai >= 60:
#   print("Grade D")
#   print("Tidak Lulus")
# elif nilai < 60:
#   print("Grade E")
#   print("DO aja lu")

# 3- belanja barang keranjang
# keranjang = []

# def tambahkeranjang(barang):
#   keranjang.append(barang)

# def lihatkeranjang(pilihan, keranjang):
#   if pilihan == "y":
#     print(keranjang)

# while True:
#   belanjaan = input("beli apa ? ")
#   tambahkeranjang(belanjaan)
#   pilihan = input("lihat keranjang (y/n) ? ")
#   lihatkeranjang(pilihan, keranjang)
#   keluar = input("selesai (y/n) ? ")
#   if keluar == "y":
#     break

# print(keranjang)

# 4 - Kalkulator gampang
# def tambah(a, b):
#   return a + b

# def kurang(a, b):
#   return a - B

# def kali(a, b):
#   return a * B

# def bagi(a, b):
#   return a / b

# def kalkulator(a, b, operasi):
#   if operasi == "tambah":
#     print("Hasil:", tambah(a, b))
#   elif operasi == "kurang":
#     print("Hasil:", kurang(a, b))
#   elif operasi == "kali":
#     print("Hasil:", kali(a,b))
#   elif operasi == "bagi":
#     print("Hasil:", bagi(a, b))
#   else:
#     print("Operasi tidak valid")
#     return

# angka_1 = int(input("Masukkan Angka Pertama: "))
# angka_2 = int(input("Masukkan Angka Kedua: "))
# operasi = input("Masukkan Operasi: ").lower()

# kalkulator(angka_1, angka_2, operasi)