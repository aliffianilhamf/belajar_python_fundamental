first_name = "Aliffian"
age = 22
tinggi_badan = 165.3
apakah_merokok = False 


print(first_name)
print(age)
print(tinggi_badan)
print(apakah_merokok)

# Fstring
print(f"""
      Nama saya {first_name}, 
      umurnya {age}, 
      tinggi badan {tinggi_badan}, 
      apakah merokok ? {apakah_merokok}""")

# print("There are many variations of passages of Lorem Ipsum available, but the majority have suffered alteration in some form, by injected humour, or randomised words which don't look even slightly believable. If you are going to use a passage of Lorem Ipsum, you need to be sure there isn't anything embarrassing hidden in the middle of text. All the Lorem Ipsum generators on the Internet tend to repeat predefined chunks as necessary, making this the first true generator on the Internet. It uses a dictionary of over 200 Latin words, combined with a handful of model sentence structures, to generate Lorem Ipsum which looks reasonable. The generated Lorem Ipsum is therefore always free from repetition, injected humour, or non-characteristic words etc.")
print(type(first_name))
print(type(age))
print(type(tinggi_badan))
print(type(apakah_merokok))

# Typecasting
# String ke Integer 
angka = "6"
print(f"Angka {angka} tipe datanya : {type(angka)}")
print(f"Angka {angka} tipe datanya : {type(int(angka))}")
print(f"Angka {angka} tipe datanya : {type(angka)}")

# String ke boolean
word = ""
bool_word = bool(word)
print(f"word {word} bertipe data {type(word)}")
print(f"word {word} bertipe data {type(bool(word))}")
print(bool_word)


# float ke int
number = 12.8
int_number = int(number)
print(int_number)

# int/float ke string
string_number = str(number)
print(f"{string_number} tipenya {type(string_number)}")