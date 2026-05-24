import csv

file = open("products.csv", encoding="utf-8")
reader = csv.reader(file)
next(reader)

sumi= 0

print("Нужно купить:")

for i in reader:
    name = i[0]
    count = int(i[1])
    price = int(i[2])
    sumi = sumi + count * price
    print(name, "-", count, "шт. за", price, "руб.")

print("Итоговая сумма:", sumi, "руб.")