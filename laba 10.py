print("ZADANIE 1")
swag = [14, 28, 42, 56, 115, 193]
def burmalda(x):
    return x * (21 + 5)
#a
print(map(burmalda, swag))
#b
print(list(map(lambda x: x * (21 + 5), swag)))
print()

print("ZADANIE 2")
RR = [2, 0, 0, 8]
rr = [1, 4, 8, 8]
print(list(map(lambda x, y: x * y, rr, RR)))
print()

print("ZADANIE 3")
phone = [7, 9, 2, 4, 1, 2, 7, 0, 0, 6 , 6]
phone = list(map(lambda x: x * 21, phone))
even = list(filter(lambda x: x % 2 == 0, phone))
odd = list(filter(lambda x: x % 2 != 0, phone))
print("Chetnie -", even)
print("Necetnie -", odd)
print()

print("ZADANIE 4")
minutes67 = [15, 20, 30, 45, 60]
listone = list(map(lambda x: int(x) / 21 + 2, minutes67))
listwo = list(map(lambda x: int(x) / 21 + 2, minutes67))
print(listone)
print(listwo)
