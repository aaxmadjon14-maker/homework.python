n = int(input("n = "))

for i in range(n - n % 2, 0, -2):
    print(i, end=" ")