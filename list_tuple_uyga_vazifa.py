# Python Homework - List and Tuple
# 1-masala
a = int(input("a = "))
b = int(input("b = "))

sonlar = []
for i in range(a, b + 1):
    if i % 2 == 0:
        sonlar.append(i)

print(sonlar)


# 2-masala
t = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)

print(t[3], t[-4])


# 3-masala
royxat = [(10, 20, 40), (40, 50, 60), (70, 80, 90)]

yangi_royxat = []
for t in royxat:
    yangi_tuple = (t[0], t[1], 100)
    yangi_royxat.append(yangi_tuple)

print(yangi_royxat)


# 4-masala
matn = input("Matn kiriting: ")
matn = matn.replace(" ", "")

belgilar = tuple(matn)
print(belgilar)


# 5-masala
royxat = [[1, 2, 3], [4, 5, 6], [10, 11, 12], [7, 8, 9]]

eng_katta = royxat[0]
eng_katta_yigindi = 0

for son in eng_katta:
    eng_katta_yigindi += son

for ichki_royxat in royxat:
    yigindi = 0
    for son in ichki_royxat:
        yigindi += son

    if yigindi > eng_katta_yigindi:
        eng_katta_yigindi = yigindi
        eng_katta = ichki_royxat

print(eng_katta)


# 6-masala
sonlar = [1, 2, 3, 4]
matn = "emp"

yangi_royxat = []
for son in sonlar:
    yangi_royxat.append(matn + str(son))

print(yangi_royxat)
