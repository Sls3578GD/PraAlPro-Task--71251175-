# Soal 1.3
modal_awal_Erika = 200_000_000
target = 400_000_000
bunga = 0.10

tahun = 0
uang = modal_awal_Erika

print("=== Simulasi Pertumbuhan Deposito ===")

while uang < target:
    uang = uang * (1 + bunga)
    tahun += 1
    print(f"Tahun ke-{tahun}: Rp {uang:,.0f}")

print("\n=== Kesimpulan ===")
print(f"Waktu yang dibutuhkan : {tahun} tahun")
print(f"Jumlah uang akhir     : Rp {uang:,.0f}")