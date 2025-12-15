judul = "Program Kalkulator Sederhana dengan Match Case"

# upper()
print(judul.upper())
# lower()
print(judul.lower())
# capitalize()
print(judul.capitalize())
# title()
print(judul.title())

# stip()
teks = "   Halo, Selamat Datang di Python Programming   "
print(f"\nTeks sebelum strip: '{teks}'")
print(f"Teks setelah strip: '{teks.strip()}'")
# lstrip()
print(f"Teks setelah lstrip: '{teks.lstrip()}'")
# rstrip()
print(f"Teks setelah rstrip: '{teks.rstrip()}'")

# split()
kata_kata = judul.split()
print(f"\nTeks sebelum split: {judul}")
print(f"\nTeks setelah split: {kata_kata}")

# split(sep)
tanggal = "2024-06-15"
komponen_tanggal = tanggal.split("-")
print(f"\nTeks sebelum split dengan sep '-': {tanggal}")
print(f"Teks setelah split dengan sep '-': {komponen_tanggal}")

# replace()
# replace(value_yang_dicari, value_pengganti)
teks_baru = judul.replace("Kalkulator", "Kalkulasi")
print(f"\nTeks sebelum replace: {judul}")
print(f"Teks setelah replace: {teks_baru}")

# join()
kata_list = ["Python", "adalah", "bahasa", "pemrograman", "yang", "menyenangkan"]
kalimat = " ".join(kata_list)
print(f"\nList sebelum join: {kata_list}")
print(f"Kalimat setelah join: {kalimat}")

# startswith()
print(f"\nJudul: {judul}")
print(f"\nApakah judul dimulai dengan 'Program'? {judul.startswith('Program')}")
# endswith()
print(f"Apakah judul diakhiri dengan 'Sederhana dengan Match Case'? {judul.endswith('Sederhana dengan Match Case')}")
# find()
posisi = judul.find("Kalkulator")
print(f"Posisi kata 'Kalkulator' dalam judul: {posisi}")

combine_digit = "123asc456"
for digit in combine_digit : 
    # cek apakah digit merupakan angka / isdigit()
    if digit.isdigit() :
        print(digit)
        
    
