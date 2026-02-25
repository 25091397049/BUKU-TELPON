# Simulasi Buku Telepon Sederhana

buku_telepon = {}

def tambah_kontak(nama, nomor):
    buku_telepon[nama] = nomor
    print(f"Kontak {nama} berhasil ditambahkan.")

def lihat_kontak():
    if not buku_telepon:
        print("Buku telepon kosong.")
    else:
        for nama, nomor in buku_telepon.items():
            print(f"{nama} : {nomor}")

def cari_kontak(nama):
    if nama in buku_telepon:
        print(f"Nomor {nama} adalah {buku_telepon[nama]}")
    else:
        print("Kontak tidak ditemukan.")

def hapus_kontak(nama):
    if nama in buku_telepon:
        del buku_telepon[nama]
        print(f"Kontak {nama} berhasil dihapus.")
    else:
        print("Kontak tidak ditemukan.")

# Contoh penggunaan
tambah_kontak("Andi", "081234567890")
tambah_kontak("Budi", "082145678901")
lihat_kontak()
cari_kontak("Andi")
hapus_kontak("Budi")
lihat_kontak()