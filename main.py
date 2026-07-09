from koneksi import db, cursor
import time
import os
import csv
def tambah_buku():
    judul = input("Judul buku: ")
    penulis = input("Penulis: ")
    tahun = int(input("Tahun: "))  
    sql = """
    INSERT INTO buku (judul, tahun, penulis)
    VALUES (%s, %s, %s)
    """
    data = (judul, tahun, penulis)
    cursor.execute(sql, data)
    db.commit()
    print("Buku berhasil ditambahkan!")

def lihat_buku():
    cursor.execute("SELECT * FROM buku")
    hasil = cursor.fetchall()
    print("\n=== DAFTAR BUKU ===")
    for data in hasil:
        print(f"\nID      : {data[0]}")
        print(f"Judul   : {data[1]}")
        print(f"Penulis : {data[2]}")
        print(f"Tahun   : {data[3]}")
        print(f"Status  : {data[4]}")

def cari_buku():
    kata_kunci = input("Masukkan judul buku: ")
    sql = """
    SELECT * FROM buku
    WHERE judul LIKE %s
    """
    cursor.execute(sql, ("%" + kata_kunci + "%",))
    hasil = cursor.fetchall()
    if len(hasil) == 0:
        print("Buku tidak di temukan.")
    else:
        print("\n=== HASIL PENCARIAN ===")
        for data in hasil:
            print(f"\nID      : {data[0]}")
            print(f"Judul   : {data[1]}")
            print(f"Penulis : {data[2]}")
            print(f"Tahun   : {data[3]}")

def hapus_buku():
    id_buku = input("Masukkan ID buku yang akan dihapus: ")
    sql = "DELETE FROM buku WHERE id = %s"
    cursor.execute(sql, (id_buku,))
    db.commit()
    if cursor.rowcount > 0:
        print("Buku berhasil dihapus!")
    else:
        print("ID buku tidak ditemukan!")
def edit_buku():
    id_buku = input("Masukkan ID buku yang akan diedit: ")

    judul = input("Judul baru: ")
    penulis = input("Penulis baru: ")
    tahun = input("Tahun baru: ")

    sql = """
    UPDATE buku
    SET judul=%s, tahun=%s, penulis=%s
    WHERE id=%s
    """

    data = (judul, tahun, penulis, id_buku)
    cursor.execute(sql, data)
    db.commit()

    if cursor.rowcount > 0:
        print("Buku berhasil diupdate!")
    else:
        print("ID tidak  ditemukan!")

def pinjam_buku():
    siswa_id = int(input("ID Siswa : "))
    buku_id = int(input("ID Buku : "))
    sql = """
    INSERT INTO peminjaman 
    (siswa_id, buku_id, tanggal_pinjam)
    VALUES (%s, %s, CURDATE())
    """
    data = (siswa_id, buku_id)
    cursor.execute(
        "UPDATE buku SET status='Dipinjam' WHERE id=%s",
        (buku_id,)
    )
    db.commit()

    print("Buku Berhasil Dipinjam!")

def lihat_peminjam():
    sql = """
    SELECT siswa.nama,
           buku.judul,
           peminjaman.tanggal_pinjam
    FROM peminjaman
    JOIN siswa ON peminjaman.siswa_id = siswa.id
    JOIN buku ON peminjaman.buku_id = buku.id
    """

    cursor.execute(sql)
    hasil = cursor.fetchall()
    print("\n===== DATA PEMINJAM =====")
    if len(hasil) == 0:
        print("Belum ada data peminjam.")
        return
    for no, data in enumerate(hasil, start=1):
        print(f"{no} {data[0]}")
        print(f"Judul Buku : {data[1]}")
        print(f"Tanggal : {data[2]}")
        print("-" * 30)

def kembalikan_buku():
    id_pinjam = int(input("Masukkan ID peminjam: "))
    sql = """
    SELECT buku_id
    FROM peminjaman
    WHERE id = %s
    """
    cursor.execute(sql, (id_pinjam,))
    data = cursor.fetchone()
    if data:
        buku_id = data[0]
        sql = """
        UPDATE peminjaman 
        SET tanggal_kembali = CURDATE()
        WHERE id = %s
        """
        cursor.execute(sql, (id_pinjam,))
        sql = """
        UPDATE buku
        SET status ='Tersedia'
        WHERE id = %s
        """
        cursor.execute(sql, (buku_id,))
        db.commit()
        print("Buku berhasil dikembalikan.")
    else:
        print("ID peminjam tidak valid.")

def login():
    kesempatan = 3
    while kesempatan > 0:
        username = input("username: ")
        password = input("password: ")
        if username == "yahya" and password == "123":
            print("Login berhasil")
            print("Selamat datang, Admin!")
            return True
        else:
            kesempatan -= 1
            print(f"Login gagal! Sisa percobaan: {kesempatan}")
    print("Anda telah 3 kali gagal login. Progra di tutup.")
    print("Akun dikunci selama 30 detik.")
    time.sleep(30)
    return False

def laporan():
    sql = """
    SELECT
    peminjaman.id,
    siswa.nama,
    buku.judul,
    peminjaman.tanggal_pinjam,
    peminjaman.tanggal_kembali
    FROM peminjaman
    JOIN siswa ON peminjaman.siswa_id = siswa.id
    JOIN buku ON peminjaman.buku_id = buku.id;
    """
    cursor.execute(sql)
    hasil = cursor.fetchall()
    print("\n==== LAPORAN PEMINJAM ====")
    for data in hasil:
        print(f"\nID : {data[0]}")
        print(f"Nama : {data[1]}")
        print(f"judul : {data[2]}")
        print(f"Pinjam : {data[3]}")
        print(f"Kembali :  {data[4]}")
        print("-" * 30)

def dashboard():
    sql = "SELECT COUNT(*) FROM buku"
    cursor.execute(sql)
    total_buku = cursor.fetchone()[0]
    sql = "SELECT COUNT(*) FROM buku WHERE status='Tersedia'"
    cursor.execute(sql)
    tersedia = cursor.fetchone()[0]
    sql = "SELECT COUNT(*) FROM buku WHERE status='Dipinjam'"
    cursor.execute(sql)
    dipinjam = cursor.fetchone()[0]
    sql = "SELECT COUNT(*) FROM siswa"
    cursor.execute(sql)
    total_siswa = cursor.fetchone()[0]
    sql = "SELECT COUNT(*) FROM peminjaman"
    cursor.execute(sql)
    total_peminjaman = cursor.fetchone()[0]

    print("\n===== DASHBOARD =====")
    print(f"Total Buku     : {total_buku}")
    print(f"Buku Tersedia  : {tersedia}")
    print(f"Buku Dipinjam  : {dipinjam}")
    print(f"Total Siswa    : {total_siswa}")
    print(f"Total peminjam : {total_peminjaman}")

def export_laporan():
    sql = """
    SELECT
    peminjaman.id,
    siswa.nama,
    buku.judul,
    peminjaman.tanggal_pinjam,
    peminjaman.tanggal_kembali
    FROM peminjaman
    JOIN siswa ON peminjaman.siswa_id = siswa.id
    JOIN buku ON peminjaman.buku_id = buku.id
    """
    cursor.execute(sql)
    data = cursor.fetchall()
    with open ("laporan_peminjaman.txt", "w")as file:
        file.write("===== LAPORAN PEMINJAMAN =====\n\n")
        for row in data:
            file.write(f"ID : {row[0]}\n")
            file.write(f"Nama : {row[1]}\n")
            file.write(f"Judul : {row[2]}\n")
            file.write(f"Pinjam : {row[3]}\n")
            file.write(f"Kembali : {row[4]}\n")
            file.write(f"----------------------\n")
        print("Laporan berhasil disimpan ke laporan_peminjaman.txt")

def export_csv():
    sql = """
    SELECT
    peminjaman.id,
    siswa.nama,
    buku.judul,
    peminjaman.tanggal_pinjam,
    peminjaman.tanggal_kembali
    FROM peminjaman
    JOIN siswa ON peminjaman.siswa_id = siswa.id
    JOIN buku ON peminjaman.buku_id = buku.id;
    """
    cursor.execute(sql)
    data = cursor.fetchall()
    with open ("laporan_peminjaman.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        #header
        writer.writerow(["ID", "Nama", "Judul", "Tanggal pinjam", "Tanggal kembali"])
        #data
        writer.writerows(data)
    print("Laporan berhasil diexport ke laporan_peminjaman.csv")

def backup_database():
    hasil = os.system("mysqldump -u pythonuser -p perpustakaan > backup.sql")
    if hasil == 0:
        print("Backup berhasil!")
    else: 
        print("Backupp gagal.")

if login():
    while True:
        print("\n== MENU ==")
        print("1. Tambah Buku")
        print("2. Lihat Buku")
        print("3. Cari Buku")
        print("4. Hapus Buku")
        print("5. Edit Buku")
        print("6. Pinjam Buku")
        print("7. Lihat Data Peminjam")
        print("8. Kembalikan Buku")
        print("9. Laporan")
        print("10. Dashboard")
        print("11. Export Laporan")
        print("12. Export CSV")
        print("13. Backup Database")
        print("14. Keluar")

        pilihan = input("Pilih: ")
        if pilihan == "1":
            tambah_buku()

        elif pilihan == "2":
            lihat_buku()
    
        elif pilihan == "3":
            cari_buku()

        elif pilihan == "4":
            hapus_buku()

        elif pilihan == "5":
            edit_buku()
    
        elif pilihan == "6":
            pinjam_buku()

        elif pilihan == "7":
            lihat_peminjam()

        elif pilihan == "8":
            kembalikan_buku()

        elif pilihan == "9":
            laporan()

        elif pilihan == "10":
            dashboard()

        elif pilihan == "11":
            export_laporan()

        elif pilihan == "12":
            export_csv()

        elif pilihan == "13":
            backup_database()

        elif pilihan == "14":
            print("terima kasih.")
            break

        else:
            print("Pilihan tidak valid!")

