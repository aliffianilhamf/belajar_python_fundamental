angka1 = float(input("Masukkan angka pertama: "))
angka2 = float(input("Masukkan angka kedua: "))
operator = input("Masukkan operator (+, -, *, /): ")

match operator : 
    case "+" : 
        print(f"hasil : {angka1} {operator} {angka2} = {angka1 + angka2}")
    case "-" :
        print(f"hasil : {angka1} {operator} {angka2} = {angka1 - angka2}")
    case "*" :
        print(f"hasil : {angka1} {operator} {angka2} = {angka1 * angka2}")
    case "/" :
        if angka2 != 0 :
            print(f"hasil : {angka1} {operator} {angka2} = {angka1 / angka2}")
        else :
            print("Angka kedua tidak boleh nol")
    case _:
        print("Operator tidak valid")
        
        
print("Program Selesai")