# Tapsirma

Sanlar = [5, 9, 6, 2, 7, 3, 1, 8, 4, 7]
tartiplew = sorted(Sanlar)
terisqaray = Sanlar[::-1]
tabiw = Sanlar[2]
tabiw1 = Sanlar[1]
qayta_shigariw = Sanlar.copy()
copy_del = Sanlar.copy()
del copy_del[-2:]
birlestiriw = [2]
birlestiriw1 = [6]
birlestiriw.extend(birlestiriw1)
uzinligi = len(Sanlar)
shigariw = Sanlar + [10]
alip_taslaw = Sanlar[:-3:]
Sanlar.clear()

print(f"Tartiplew: {tartiplew}"f"\nTerisqaray: {terisqaray}"f"\nTabiw: {tabiw}"
      f"\nTabiw1: {tabiw1}"f"\nNusqalaw: {qayta_shigariw}"
      f"\nBirlestiriw: {birlestiriw}"f"\nUzinligi: {uzinligi}"
      f"\nShigariw: {shigariw}"f"\nAlip_taslaw: {alip_taslaw}"
      f"\nTazalaw: {Sanlar}")