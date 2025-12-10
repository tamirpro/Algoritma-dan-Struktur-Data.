listKota = [
    'jakarta', 'surabaya', 'depok', 'bekasi', 'solo', 'jokjakarta', 'makassar', 'pangkal pinang', 'bali', 'medan', 'padang'
]
kotaYangDicari = input('ketik nama kota yang kamu cari: ')
for i, kota in enumerate(listKota):
    # kita ubah katanya ke lowercase agar
    # menjadi case insentive
    if kota.lower() == kotaYangDicari.lower():
        print('kota yang anda cari berada pada indeks', i)
        break
else:
    print('Maaf, kota yang anda cari tidak ada')