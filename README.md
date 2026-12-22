# İHA Uçuş Kayıtlarında Sahte GPS Tespiti (demo)

Uçuş kaydını okuyup fiziksel olarak imkânsız hareketleri bulan bir Python aracı.

## Kurallar
- İmkânsız hız: 50 m/s üstü
- Ani irtifa değişimi: 20 m/s üstü
- Kesilen veri: 3 saniyeden uzun boşluk

## Çalıştırma
python oku.py

Okunacak dosyanın adı oku.py içindeki open(...) satırından değiştirilir.

## Notlar
- Veriler simülasyondur, gerçek bir İHA'dan alınmamıştır.
- Konum yavaş yavaş kaydırılırsa bu kurallar saldırıyı kaçırabilir.
- Proje geliştirme aşamasındadır.
