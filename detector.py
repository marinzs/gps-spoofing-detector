import csv
import math

def mesafe(enlem1, boylam1, enlem2, boylam2):
    R = 6371000  # Dünya'nın yarıçapı, metre
    d_enlem = math.radians(enlem2 - enlem1)
    d_boylam = math.radians(boylam2 - boylam1)
    a = (math.sin(d_enlem / 2) ** 2
         + math.cos(math.radians(enlem1)) * math.cos(math.radians(enlem2))
         * math.sin(d_boylam / 2) ** 2)
    return 2 * R * math.asin(math.sqrt(a))

irtifalar = []
zamanlar = []
enlemler = []
boylamlar = []

with open("flight_clean.csv", encoding="utf-8") as dosya:
    okuyucu = csv.DictReader(dosya)
    for satir in okuyucu:
        irtifa = float(satir["irtifa_m"])
        irtifalar.append(irtifa)

        zaman = float(satir["zaman_s"])
        zamanlar.append(zaman)

        enlem = (float(satir["enlem"]))
        enlemler.append(enlem)

        boylam=float(satir["boylam"])
        boylamlar.append(boylam)

print("Satır sayısı:", len(irtifalar))
print(min(irtifalar),max(irtifalar))
print(zamanlar[-1]-zamanlar[0])
print(enlemler[0], boylamlar[0])
print(mesafe(enlemler[0],boylamlar[0],enlemler[1],boylamlar[1]))

hizlar = []

for i in range(1,len(enlemler)):
    m = mesafe(enlemler[i-1],boylamlar[i-1],enlemler[i],boylamlar[i])
    sure= zamanlar[i]-zamanlar[i-1]
    hiz= m/sure
    hizlar.append(hiz)

print("Hız sayısı:",len(hizlar))
print("En yuksek hız:", max(hizlar))


HIZ_SINIRI=50
uyari_sayisi=0

for i in range(len(hizlar)):
    if(hizlar[i]>HIZ_SINIRI):
        print("ŞÜPHELİ! Saniye:", zamanlar[i+1], "HIZ:", hizlar[i])
        uyari_sayisi=uyari_sayisi+1
print("Toplam uyarı:", uyari_sayisi)

IRTIFA_SINIRI = 20
irtifa_uyari = 0

for i in range(1,len(irtifalar)):
    fark=irtifalar[i]-irtifalar[i-1]
    sure=zamanlar[i]-zamanlar[i-1]
    dikey_hiz = fark/sure

    if abs(dikey_hiz)>IRTIFA_SINIRI:
        print("ŞÜPHELİ İRTİFA! Saniye:", zamanlar[i],"Dikey hız:",dikey_hiz)
        irtifa_uyari = irtifa_uyari + 1
print("İrtifa Uyarısı:",irtifa_uyari)

KESINTI_SINIRI= 3
kesinti_uyari=0

for i in range(1,len(zamanlar)):
    sure = zamanlar[i]-zamanlar[i-1]
    if(sure>KESINTI_SINIRI):
        print("VERİ KESİLDİ! Başlangıç:",zamanlar[i-1],"Bitiş:",zamanlar[i])
        kesinti_uyari=kesinti_uyari+1
print("Kesinti uyarısı:", kesinti_uyari)


