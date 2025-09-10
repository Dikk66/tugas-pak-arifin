#tugas 1 variabel
#int
a=10
print(type(a))
print("jossjiss")
#float
b=10,5
print(type(b))
#string
nama='witooo'
print(type(nama))
#list
angka=(1,2,3,4,5)
print(type(angka))
angka.append(6)
print(angka)

#tugas 2 list dan manipulasi
belanja = ("beras", "minyak", "telur")
belanja.append("gula")
belanja.append("kopi")
print("Daftar Belanja:")
for item in belanja:
 print("-", item)

#tugas 3 Dictionary 
harga = {
"beras": 12.000,
"minyak": 17.000,
"telur": 24.000,
"gula":15.000,
"kopi":20.000
}
total = sum(harga.values())
print("Daftar harga belanjaan :")
for barang, harga in harga.items():
    print(f"- {barang} : Rp{harga}")

print("Total harga semua belanjaan: Rp", total)

#fungsi
def lingkaran(r):
 luas = 3.14 * r * r
 keliling = 2 * 3.14 * r
 return luas
jari_jari = 5
luas, keliling = lingkaran(jari_jari)
print("Luas lingkaran:", luas)
print("Keliling lingkaran:", keliling)
print("Luas lingkaran:", lingkaran(jari_jari))

#percabangan
usia = int(input("Masukkan usia Anda: "))

if 0 <= usia <= 10:
    print("Anak")
elif 13 <= usia <= 23:
    print("Remaja")
elif 24 <= usia <= 49:
    print("Dewasa")
elif usia >= 50:
    print("Lansia")
else:
    print("Usia tidak valid")