# ==============================
# Program Menghitung Keuntungan Emas
# ==============================

# Pembelian pertama
berat_awal = 25                      # gram
harga_beli_awal = 650_000            # Rp/gram
harga_sekarang_1 = 685_000           # Rp/gram

modal_awal = berat_awal * harga_beli_awal
nilai_sekarang_1 = berat_awal * harga_sekarang_1

keuntungan_1 = nilai_sekarang_1 - modal_awal
persen_untung_1 = (keuntungan_1 / modal_awal) * 100

# Tampilkan hasil pembelian pertama
print("=== Pembelian Pertama ===")
print(f"Modal awal           : Rp {modal_awal:,}")
print(f"Nilai sekarang       : Rp {nilai_sekarang_1:,}")
print(f"Keuntungan           : Rp {keuntungan_1:,}")
print(f"Keuntungan (%)       : {persen_untung_1:.2f}%\n")

# Pembelian kedua
berat_kedua = 15                     # gram
harga_beli_kedua = 685_000           # Rp/gram

modal_kedua = berat_kedua * harga_beli_kedua

# Total kepemilikan
total_berat = berat_awal + berat_kedua
total_modal = modal_awal + modal_kedua

# Harga naik lagi
harga_sekarang_2 = 715_000           # Rp/gram
nilai_sekarang_2 = total_berat * harga_sekarang_2

keuntungan_2 = nilai_sekarang_2 - total_modal
persen_untung_2 = (keuntungan_2 / total_modal) * 100

# Tampilkan hasil akhir
print("=== Total Setelah Pembelian Kedua ===")
print(f"Total berat emas     : {total_berat} gram")
print(f"Total modal          : Rp {total_modal:,}")
print(f"Nilai emas sekarang  : Rp {nilai_sekarang_2:,}")
print(f"Keuntungan total     : Rp {keuntungan_2:,}")
print(f"Keuntungan total (%) : {persen_untung_2:.2f}%")