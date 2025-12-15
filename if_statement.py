angka1 = float(input("Masukkan angka pertama: "))
angka2 = float(input("Masukkan angka kedua: "))
operator = input("Masukkan operator (+, -, *, /): ")

result = 0
if operator == "+" :
    result = angka1 + angka2
    print(f"hasil : {angka1} {operator} {angka2} = {result}")
elif operator == "-" : 
    result = angka1 - angka2
    print(f"hasil : {angka1} {operator} {angka2} = {result}")
elif operator == "*" : 
    result = angka1 * angka2
    print(f"hasil : {angka1} {operator} {angka2} = {result}")
elif operator == "/" : 
    if angka2 != 0 : 
        result = angka1 / angka2
        print(f"hasil : {angka1} {operator} {angka2} = {result}")
    else:
        print("Angka kedua tidak boleh nol")
else : 
    print("Error : Operator tidak valid")

print("Program Selesai")
