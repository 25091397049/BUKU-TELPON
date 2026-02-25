def deduplikasi(lst):
    seen = set()
    hasil = []
    for item in lst:
        if item not in seen:
            hasil.append(item)
            seen.add(item)
    return hasil

# Contoh
print(deduplikasi([1,2,2,3,4,3,5]))

def intersection(arr1, arr2):
    set2 = set(arr2)
    return [x for x in arr1 if x in set2]

# Contoh
print(intersection([1,2,3,4], [3,4,5,6]))
def is_anagram(s1, s2):
    if len(s1) != len(s2):
        return False
    
    count = {}
    
    for char in s1:
        count[char] = count.get(char, 0) + 1
    
    for char in s2:
        if char not in count:
            return False
        count[char] -= 1
        if count[char] < 0:
            return False
    
    return True

# Contoh
print(is_anagram("listen", "silent"))

def first_recurring_char(s):
    seen = set()
    for char in s:
        if char in seen:
            return char
        seen.add(char)
    return None

# Contoh
print(first_recurring_char("abcaed"))

def buku_telepon():
    kontak = {}
    
    while True:
        print("\n1. Tambah Kontak")
        print("2. Cari Kontak")
        print("3. Tampilkan Semua")
        print("4. Keluar")
        
        pilihan = input("Pilih menu: ")
        
        if pilihan == "1":
            nama = input("Nama: ")
            nomor = input("Nomor: ")
            kontak[nama] = nomor
            print("Kontak berhasil ditambahkan.")
        
        elif pilihan == "2":
            nama = input("Masukkan nama: ")
            if nama in kontak:
                print(f"Nomor {nama}: {kontak[nama]}")
            else:
                print("Kontak tidak ditemukan.")
        
        elif pilihan == "3":
            for nama, nomor in kontak.items():
                print(f"{nama}: {nomor}")
        
        elif pilihan == "4":
            print("Keluar dari program.")
            break
        
        else:
            print("Pilihan tidak valid.")

# Jalankan program
buku_telepon()
