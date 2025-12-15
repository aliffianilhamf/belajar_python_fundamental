
def sum(a, b, c):
    """
    Fungsi untuk menjumlahkan tiga bilangan
    
    Args:
        a (float): Bilangan pertama
        b (float): Bilangan kedua
        c (float): Bilangan ketiga
    
    Returns:
        float: Hasil penjumlahan a + b + c
    """
    return a + b + c


# Fungsi multiply untuk mengalikan tiga bilangan
def multiply(a, b, c):
    """
    Fungsi untuk mengalikan tiga bilangan
    
    Args:
        a (float): Bilangan pertama
        b (float): Bilangan kedua
        c (float): Bilangan ketiga
    
    Returns:
        float: Hasil perkalian a * b * c
    """
    
    result = a * b * c
    return result

def pangkat(a, b):
    result = a
    for i in range (b):
        result = result * a
    # perulangan pertama 
        # result = 4
        # a = 2
    # perulangan kedua
        # result = 8
        # a = 2

    return a    
        


# Input dari pengguna
bilangan1 = float(input("Masukkan bilangan pertama: "))
bilangan2 = float(input("Masukkan bilangan kedua: "))
bilangan3 = float(input("Masukkan bilangan ketiga: "))

# Memanggil fungsi sum
hasil = sum(bilangan1, bilangan2, bilangan3)

# Menampilkan hasil
print(f"Hasil penjumlahan {bilangan1} + {bilangan2} + {bilangan3} = {hasil}")
