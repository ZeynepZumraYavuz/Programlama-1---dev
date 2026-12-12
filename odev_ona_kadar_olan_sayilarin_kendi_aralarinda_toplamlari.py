a = 15
b = 20
c = b
b = a
a = c

b = a + b
a = b - a
b = b - a

birinci = 1
ikinci = 1
ucuncu = birinci + ikinci
dorduncu = ikinci + ucuncu
besinci = ucuncu + dorduncu
altıncı = dorduncu + besinci
yedinci = besinci + altıncı
sekizinci = altıncı + yedinci
dokuzuncu = yedinci + sekizinci
onuncu = sekizinci + dokuzuncu

a=1
b=1
print(a)
for i in range (10):
    print(b)
    c = a + b
    a = b
    b = c
    print(c)
    sayi = 35