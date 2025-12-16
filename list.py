# List adalah salah satu tipe data pada python
# list itu bentuknya sequence yang dipisahkan oleh koma
# setiap value pada list itu di sebut items
# List itu bisa berisi tipe data yang berbeda / tidak harus memiliki tipe data yang sama

# list1 = [
#             "Ohan", # Index 0 / index -6
#             "Rafi", # index 1 / index -5
#             True,  # index 2 / index -4
#             23.5,  # Index 3 / index -3
#             21, # Index 4 / index -2
#             [ 
#                 "alip", #index 0 / index -2
#                 22 #index 1 / index -1
#             ]# index 5 / index -1
#         ]

list1 = ["Ohan", True, 12.4, 15, 1, 2, 3]

print(list1)
# Mengakses list melalui indeks
print(list1[0])
# print(list1[5][0])
print(list1[-3])

# Mengakses list menggunakan slice operator ([start:stop])
# [start:stop], [2:5]
# Start itu adalah index mulainya
# stop itu adalah sebelum nilai stop
print("*"*10, "Menggunakan slice", "*"*10)
print(list1)
print(list1[2:5])

