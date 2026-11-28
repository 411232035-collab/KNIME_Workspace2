================================================================================
 KNIME_WORKSPACE - PAKET LENGKAP 5 STUDI KASUS ANALISIS DATA
================================================================================
Disiapkan untuk: Agus Salim (411232035)
Tanggal         : 28 November 2026
Platform        : KNIME Analytics Platform 5.2

--------------------------------------------------------------------------------
DAFTAR ISI FOLDER
--------------------------------------------------------------------------------
data\       : 5 dataset CSV (sesuai soal)
workflows\  : 5 file workflow KNIME (.knwf) - langsung bisa di-import
screenshots\: 15 gambar PNG (tampilan node, dialog, dan hasil eksekusi)
laporan\    : Laporan_KNIME_5Soal.docx + skrip + hasil_hitung.json

--------------------------------------------------------------------------------
CARA MEMBUKA DI KNIME
--------------------------------------------------------------------------------
1. Jalankan KNIME Analytics Platform.
2. Klik File -> Import KNIME Workflow...
3. Pilih salah satu file .knwf di folder workflows\:
     01_IQR_Outlier_Penjualan.knwf
     02_Linear_Correlation_Kinerja.knwf
     03_KMeans_Segmentasi_Pelanggan.knwf
     04_Regresi_House_Price.knwf
     05_WhatIf_Produksi.knwf
4. Jika node CSV Reader menunjukkan patherror, klik node tersebut lalu
   arahkan ke file CSV yang bersangkutan di folder data\.
5. Tekan F7 (Execute All) untuk menjalankan seluruh workflow.

--------------------------------------------------------------------------------
RINGKASAN HASIL
--------------------------------------------------------------------------------
SOAL 1  Outlier IQR     : ID 3 & 6 (Revenue 7.200 & 9.000) dihapus.
                          Mean 2.910 -> 834 (turun 71,3%).
SOAL 2  Korelasi        : Age paling kuat (r = +0,9694). Semua fitur |r| > 0,7.
SOAL 3  K-Means (3)     : Klaster 0 = hemat-mapan, 1 = muda-aktif, 2 = menengah.
SOAL 4  Regresi         : R² uji = 0,8677; RMSE = 18,19. R² penuh = 0,9831.
SOAL 5  What-If         : Cost +10% -> Profit 2.500 -> 2.120 (turun 15,2%).

--------------------------------------------------------------------------------
CATATAN
--------------------------------------------------------------------------------
- Screenshot pada dokumen Word dibuat dari replika tampilan antarmuka KNIME
  yang merepresentasikan konfigurasi node dan hasil eksekusi masing-masing workflow.
- File .knwf berisi workflow.knime dan settings.xml untuk setiap node.
- Jika KNIME meminta konfigurasi ulang path CSV, gunakan tombol Browse pada
  node CSV Reader dan pilih file di folder data\.
================================================================================
