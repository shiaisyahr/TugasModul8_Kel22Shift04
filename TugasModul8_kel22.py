# ==========================================================
# LAUNDRYEXPRESS - Laporan Praktikum Pemrograman Dasar
# ==========================================================
import tkinter as tk                      # GUI: Tkinter
from tkinter import ttk, messagebox

# ==========================================================
# BAGIAN 1: DATA  (Modul 1: Variabel, Tipe Data, List & Dict)
# ==========================================================
NAMA_TOKO = "LaundryExpress"              # String
BIAYA_EXPRESS = 0.5                       # Float (tambahan 50% jika express)
LAYANAN = {                               # Dictionary: layanan -> harga satuan
    "Cuci Kering (per kg)": 5000,
    "Cuci Setrika (per kg)": 7000,
    "Setrika Saja (per kg)": 4000,
    "Bedcover/Selimut (per pcs)": 25000,
}
riwayat = []                              # List berisi dictionary pesanan

# Konstanta tampilan
BG, BIRU, HIJAU, ORANYE, MERAH = "#f1f7fb", "#0984e3", "#00b894", "#e17055", "#d63031"
FONT = "Segoe UI"

w = {}                                    # Tempat menyimpan widget GUI


# ==========================================================
# BAGIAN 2: LOGIKA  (Modul 2, 3, 4: If-Else, Perulangan, Function)
# ==========================================================
def format_rupiah(angka):
    """Mengubah angka menjadi format Rp 10.000."""
    return "Rp " + f"{angka:,.0f}".replace(",", ".")


def hitung_diskon(jumlah):
    """Mengembalikan persentase diskon berdasarkan jumlah cucian."""
    # Modul 2: Percabangan If-Elif-Else
    if jumlah >= 10:
        return 0.15
    elif jumlah >= 5:
        return 0.10
    else:
        return 0.0


def hitung_total(layanan, jumlah, express):
    """Menghitung subtotal, diskon, biaya express, dan total bayar."""
    subtotal = LAYANAN[layanan] * jumlah
    diskon = subtotal * hitung_diskon(jumlah)
    biaya_express = subtotal * BIAYA_EXPRESS if express else 0
    total = subtotal - diskon + biaya_express
    return subtotal, diskon, biaya_express, total


def hitung_pendapatan():
    """Menjumlahkan total semua pesanan di riwayat."""
    jumlah_uang = 0
    for pesanan in riwayat:               # Modul 3: Perulangan For
        jumlah_uang += pesanan["total"]
    return jumlah_uang


def buat_struk(nama, layanan, jumlah, subtotal, diskon, biaya_express, total):
    """Menyusun teks struk pembayaran."""
    return (f"===== STRUK {NAMA_TOKO.upper()} =====\n"
            f"Pelanggan : {nama}\n"
            f"Layanan   : {layanan}\n"
            f"Jumlah    : {jumlah:g}\n"
            f"Subtotal  : {format_rupiah(subtotal)}\n"
            f"Diskon    : -{format_rupiah(diskon)}\n"
            f"Express   : +{format_rupiah(biaya_express)}\n"
            f"----------------------------\n"
            f"TOTAL     : {format_rupiah(total)}")


# ==========================================================
# BAGIAN 3: AKSI GUI  (fungsi yang dipanggil tombol)
# ==========================================================
def refresh_riwayat():
    """Menampilkan ulang daftar pesanan dan total pendapatan."""
    w["listbox"].delete(0, "end")
    for nomor, p in enumerate(riwayat, start=1):      # Modul 3: Perulangan For
        tipe = "Express" if p["express"] else "Reguler"
        w["listbox"].insert(
            "end",
            f"{nomor}. {p['nama']} | {p['layanan']} | {p['jumlah']:g} | "
            f"{tipe} | {format_rupiah(p['total'])}")
    w["pendapatan"].config(text="Total Pendapatan: " + format_rupiah(hitung_pendapatan()))


def proses_pesanan():
    """Validasi input, hitung biaya, simpan ke riwayat, tampilkan struk."""
    nama = w["nama"].get().strip()
    layanan = w["layanan"].get()

    # Modul 2: Validasi input dengan If-Else
    if nama == "":
        messagebox.showwarning("Peringatan", "Nama pelanggan belum diisi!")
        return
    try:
        jumlah = float(w["jumlah"].get().replace(",", "."))
    except ValueError:
        messagebox.showerror("Error", "Jumlah harus berupa angka!")
        return
    if jumlah <= 0:
        messagebox.showerror("Error", "Jumlah harus lebih dari 0!")
        return

    express = w["express"].get()
    subtotal, diskon, biaya_express, total = hitung_total(layanan, jumlah, express)

    riwayat.append({"nama": nama, "layanan": layanan, "jumlah": jumlah,
                    "express": express, "total": total})

    w["struk"].config(text=buat_struk(nama, layanan, jumlah,
                                      subtotal, diskon, biaya_express, total))
    refresh_riwayat()

    # Kosongkan form
    w["nama"].delete(0, "end")
    w["jumlah"].delete(0, "end")
    w["express"].set(False)


def hapus_terpilih():
    """Menghapus pesanan yang dipilih di daftar."""
    pilihan = w["listbox"].curselection()
    if not pilihan:                       # Modul 2
        messagebox.showinfo("Info", "Pilih pesanan yang ingin dihapus dulu.")
    else:
        del riwayat[pilihan[0]]
        refresh_riwayat()


def reset_semua():
    """Menghapus seluruh riwayat setelah konfirmasi."""
    if riwayat and messagebox.askyesno("Konfirmasi", "Hapus semua pesanan?"):
        riwayat.clear()
        refresh_riwayat()
        w["struk"].config(text="Struk akan tampil di sini")


# ==========================================================
# BAGIAN 4: TAMPILAN GUI  (Tkinter)
# ==========================================================
def buat_input(parent, teks):
    """Membuat label + kolom isian, lalu mengembalikan Entry-nya."""
    tk.Label(parent, text=teks, bg=BG, anchor="w",
             font=(FONT, 10)).pack(fill="x")
    entry = tk.Entry(parent, font=(FONT, 11))
    entry.pack(fill="x", ipady=4, pady=(0, 8))
    return entry


def buat_tombol(parent, teks, warna, perintah):
    """Membuat tombol berwarna dengan gaya seragam."""
    return tk.Button(parent, text=teks, command=perintah, bg=warna, fg="white",
                     font=(FONT, 10, "bold"), relief="flat", padx=10, pady=4)


def buat_gui(root):
    """Menyusun semua widget ke dalam jendela utama."""
    root.title(NAMA_TOKO)
    root.geometry("520x720")
    root.resizable(False, False)
    root.configure(bg=BG)

    # --- Header ---
    tk.Label(root, text="🧺 " + NAMA_TOKO, font=(FONT, 20, "bold"),
             bg=BIRU, fg="white", pady=10).pack(fill="x")

    # --- Form input ---
    form = tk.Frame(root, bg=BG)
    form.pack(pady=12, padx=20, fill="x")

    w["nama"] = buat_input(form, "Nama Pelanggan")

    tk.Label(form, text="Jenis Layanan", bg=BG, anchor="w",
             font=(FONT, 10)).pack(fill="x")
    w["layanan"] = ttk.Combobox(form, values=list(LAYANAN.keys()),
                                state="readonly", font=(FONT, 11))
    w["layanan"].current(0)
    w["layanan"].pack(fill="x", pady=(0, 8))

    w["jumlah"] = buat_input(form, "Jumlah (kg / pcs)")

    w["express"] = tk.BooleanVar(value=False)
    tk.Checkbutton(form, text="Layanan Express (+50%)", variable=w["express"],
                   bg=BG, font=(FONT, 10)).pack(anchor="w")

    # --- Tombol proses & struk ---
    buat_tombol(root, "✔ Proses Pesanan", HIJAU,
                proses_pesanan).pack(padx=20, fill="x")

    w["struk"] = tk.Label(root, text="Struk akan tampil di sini",
                          font=("Consolas", 10), bg="white", justify="left",
                          anchor="nw", relief="groove", padx=10, pady=8, height=9)
    w["struk"].pack(padx=20, pady=10, fill="x")

    # --- Riwayat ---
    tk.Label(root, text="Riwayat Pesanan", font=(FONT, 11, "bold"),
             bg=BG).pack()
    w["listbox"] = tk.Listbox(root, font=(FONT, 9), height=7,
                              exportselection=False)
    w["listbox"].pack(padx=20, fill="x")

    baris = tk.Frame(root, bg=BG)
    baris.pack(pady=6)
    buat_tombol(baris, "🗑 Hapus Terpilih", ORANYE,
                hapus_terpilih).pack(side="left", padx=5)
    buat_tombol(baris, "♻ Reset Semua", MERAH,
                reset_semua).pack(side="left", padx=5)

    w["pendapatan"] = tk.Label(root, text="Total Pendapatan: Rp 0",
                               font=(FONT, 12, "bold"), bg=BG, fg=BIRU)
    w["pendapatan"].pack(pady=4)


# ==========================================================
# PROGRAM UTAMA
# ==========================================================
def main():
    root = tk.Tk()
    buat_gui(root)
    root.mainloop()


if __name__ == "__main__":
    main()