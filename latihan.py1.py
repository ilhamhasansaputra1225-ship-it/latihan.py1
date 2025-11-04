# Deklarasi Class
class Siswa:
    # Atribut class (sama untuk semua objek)
    sekolah = "SMK PGRI 35 Solokanjeruk"

    # Konstruktor
    def __init__(self, nama, nis, kelas):
        self.nama = nama
        self.nis = nis
        self.kelas = kelas

    # Method untuk menampilkan profil siswa
    def tampilkan_profil_siswa(self):
        print(f"Nama   : {self.nama}")
        print(f"NIS    : {self.nis}")
        print(f"Kelas  : {self.kelas}")
        print(f"Sekolah: {Siswa.sekolah}")

# Membuat objek
s1 = Siswa("Ilham", "112233", "XI RPL 3")
s2 = Siswa("Putra", "112244", "XI RPL 3")

# Menampilkan profil
s1.tampilkan_profil_siswa()
print()  # biar ada jarak
s2.tampilkan_profil_siswa()