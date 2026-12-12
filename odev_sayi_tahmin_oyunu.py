#Sayı tahmin oyunu

import random


def sayi_tahmin_oyunu():
  hedef_sayi = random.randint(1, 100)
  kalan_hak = 5

  print("1 ile 100 arasında bir sayı tuttum. Toplam 5 hakkın var!")

  while kalan_hak > 0:
    try:
      tahmin = int(input(f"\nTahminin (Kalan hak: {kalan_hak}): "))
    except ValueError:
      print("Lütfen geçerli bir tam sayı gir.")
      continue

    if tahmin < 1 or tahmin > 100:
      print("Sayı 1 ile 100 arasında olmalı.")
      continue

    if tahmin == hedef_sayi:
      print(f"Tebrikler! {6 - kalan_hak}. denemede sayıyı bildin.")
      return

    kalan_hak -= 1

    if kalan_hak == 0:
      print(f"Hakların bitti! Tuttuğum sayı {hedef_sayi} idi.")
    elif tahmin < hedef_sayi:
      print("Daha büyük bir sayı dene.")
    else:
      print("Daha küçük bir sayı dene.")


# Oyunu başlatmak için bu satır şart:
sayi_tahmin_oyunu()