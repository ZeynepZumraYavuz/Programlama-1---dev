n = int(input("n Sayısını Giriniz:"))
toplam = 0
cifttoplam = 0
besinkatitoplam = 0

for i in range (1,n+1):
    toplam = i + toplam
    
    if i % 2 == 0:
        cifttoplam +=i
        
        if i & 5 == 0:
            besinkatitoplam +=i
            
print("n'e kadar olan sayıların toplamı:", toplam)

print("n'e kadar olan çift sayıların toplamı:", cifttoplam)
print("n'e kadar olan beşin katlarının toplamı:", besinkatitoplam)