# UAS Pemrograman Dasar
# Nama : Maolia
# NIM  : 26241099
# Program Penghitung Nilai Akhir Mahasiswa

# 1. Variabel
KKM = 60
MIN_HADIR = 75

# 2. Input data dari pengguna
print("=== PROGRAM PENGHITUNG NILAI AKHIR ===")
nama = input("Nama mahasiswa     : ")
nim = input("NIM                : ")
tugas = float(input("Nilai tugas (0-100): "))
uts = float(input("Nilai UTS (0-100)  : "))
uas = float(input("Nilai UAS (0-100)  : "))
hadir = float(input("Kehadiran (0-100 %): "))

# 4 dan 5. Komparasi dan logika boolean untuk cek input
valid = (0 <= tugas <= 100 and 0 <= uts <= 100
         and 0 <= uas <= 100 and 0 <= hadir <= 100)

# 6. IF, ELIF, ELSE
if not valid:
    print("Input salah! Semua angka harus antara 0 sampai 100.")
else:
    # 3. Operasi aritmatika
    nilai_akhir = (tugas * 0.3) + (uts * 0.3) + (uas * 0.4)

    if nilai_akhir >= 85:
        grade = "A"
    elif nilai_akhir >= 70:
        grade = "B"
    elif nilai_akhir >= 60:
        grade = "C"
    elif nilai_akhir >= 50:
        grade = "D"
    else:
        grade = "E"

    lulus = nilai_akhir >= KKM and hadir >= MIN_HADIR

    print("\n=== HASIL ===")
    print("Nama        :", nama)
    print("NIM         :", nim)
    print("Nilai akhir :", round(nilai_akhir, 2))
    print("Grade       :", grade)

    if lulus:
        print("Status      : LULUS")
    elif nilai_akhir < KKM and hadir < MIN_HADIR:
        print("Status      : TIDAK LULUS (nilai dan kehadiran kurang)")
    elif nilai_akhir < KKM:
        print("Status      : TIDAK LULUS (nilai kurang)")
    else:
        print("Status      : TIDAK LULUS (kehadiran kurang)")