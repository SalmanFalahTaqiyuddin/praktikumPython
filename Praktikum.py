umur = 25              
pi = 3.14             
nama = "Salman Falah Taqiyuddin"  
hobi = ["membaca", "menulis", "bersepeda"]  

print("1. Variabel dan Tipe Data")
print(f"Tipe data dari 'umur' adalah: {type(umur)}")
print(f"Tipe data dari 'pi' adalah: {type(pi)}")
print(f"Tipe data dari 'nama' adalah: {type(nama)}")
print(f"Tipe data dari 'hobi' adalah: {type(hobi)}")

print("\n") 

belanjaan = ["beras", "minyak", "telur"]

belanjaan.append("gula")
belanjaan.append("kopi")

print("2. List dan Manipulasi")
print("Daftar belanjaan:")
for item in belanjaan:
    print(item)

print("\n") 

harga_belanjaan = {
    "beras": 12000,
    "minyak": 17000,
    "telur": 24000,
    "gula": 15000,
    "kopi": 20000
}

total_harga = sum(harga_belanjaan.values())
print("3. Dictionary")
print(f"Harga belanjaan: {harga_belanjaan}")
print(f"Total harga semua belanjaan adalah: Rp {total_harga:,.2f}".replace(",", "_").replace(".", ",").replace("_", "."))

print("\n") 
import math

def hitung_lingkaran(jari_jari):
    luas = math.pi * (jari_jari ** 2)
    keliling = 2 * math.pi * jari_jari
    return luas, keliling

jari_jari = 7
luas_lingkaran, keliling_lingkaran = hitung_lingkaran(jari_jari)

print("4. Fungsi")
print(f"Untuk lingkaran dengan jari-jari {jari_jari}:")
print(f"Luasnya adalah: {luas_lingkaran:.2f}")
print(f"Kelilingnya adalah: {keliling_lingkaran:.2f}")

print("\n") 

print("5. Percabangan")
try:
    usia = int(input("Masukkan usia Anda: "))
    if 0 <= usia <= 13:
        print("Kategori: Anak")
    elif 14 <= usia <= 24:
        print("Kategori: Remaja")
    elif 25 <= usia <= 49:
        print("Kategori: Dewasa")
    elif usia >= 50:
        print("Kategori: Lansia")
    else:
        print("Usia yang dimasukkan tidak valid.")
except ValueError:
    print("Input tidak valid. Masukkan angka untuk usia.")