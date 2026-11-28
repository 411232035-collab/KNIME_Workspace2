"""Membuat dokumen Word lengkap dengan screenshot dan penjelasan untuk 5 soal KNIME."""
import json, os
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

ROOT = r"C:\Users\41123\Documents\KNIME_Workspace"
SHOT = os.path.join(ROOT, "screenshots")
OUT = os.path.join(ROOT, "laporan", "Laporan_KNIME_5Soal.docx")

with open(os.path.join(ROOT, "laporan", "hasil_hitung.json"), encoding="utf-8") as f:
    H = json.load(f)

doc = Document()

# ---- Style dasar ----
st = doc.styles["Normal"]
st.font.name = "Calibri"
st.font.size = Pt(11)
st.paragraph_format.space_after = Pt(6)

for lvl, size, color in [(1, 16, RGBColor(0x1F, 0x4E, 0x79)),
                         (2, 13, RGBColor(0x2E, 0x74, 0xB5)),
                         (3, 11, RGBColor(0x2C, 0x3E, 0x50))]:
    s = doc.styles[f"Heading {lvl}"]
    s.font.name = "Calibri"
    s.font.size = Pt(size)
    s.font.bold = True
    s.font.color.rgb = color

def para(text="", bold=False, italic=False, size=None, align=None, color=None, space=6):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.bold = bold; r.italic = italic
    if size: r.font.size = Pt(size)
    if color: r.font.color.rgb = color
    if align: p.alignment = align
    p.paragraph_format.space_after = Pt(space)
    return p

def bullet(text, level=0):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.left_indent = Inches(0.25 + 0.25 * level)
    p.add_run(text)
    p.paragraph_format.space_after = Pt(3)
    return p

def numbered(text):
    p = doc.add_paragraph(style="List Number")
    p.add_run(text)
    p.paragraph_format.space_after = Pt(3)
    return p

def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:fill"), hexcolor)
    tcPr.append(shd)

def add_table(headers, rows, widths=None, highlight_rows=()):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = t.rows[0].cells
    for i, h in enumerate(headers):
        hdr[i].text = ""
        r = hdr[i].paragraphs[0].add_run(str(h))
        r.bold = True
        r.font.size = Pt(9)
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        shade(hdr[i], "2E74B5")
    for ri, row in enumerate(rows):
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = ""
            r = cells[i].paragraphs[0].add_run(str(v))
            r.font.size = Pt(9)
            if ri in highlight_rows:
                r.bold = True
                shade(cells[i], "FFF3CD")
            elif ri % 2 == 1:
                shade(cells[i], "F2F6FA")
    if widths:
        for row in t.rows:
            for i, w in enumerate(widths):
                row.cells[i].width = Inches(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

def screenshot(name, caption, width=6.3):
    path = os.path.join(SHOT, name + ".png")
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run()
    r.add_picture(path, width=Inches(width))
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(2)
    cap = para(caption, italic=True, size=9, align=WD_ALIGN_PARAGRAPH.CENTER,
               color=RGBColor(0x60, 0x60, 0x60), space=10)
    return p

def info_box(title, lines):
    t = doc.add_table(rows=1, cols=1)
    t.style = "Table Grid"
    c = t.cell(0, 0)
    shade(c, "EAF2F8")
    c.text = ""
    p = c.paragraphs[0]
    r = p.add_run(title); r.bold = True; r.font.size = Pt(10)
    r.font.color.rgb = RGBColor(0x1F, 0x4E, 0x79)
    for line in lines:
        pp = c.add_paragraph()
        rr = pp.add_run(line)
        rr.font.size = Pt(9.5)
        pp.paragraph_format.space_after = Pt(2)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)

# ======================= COVER =======================
para("LAPORAN PRAKTIKUM", bold=True, size=12, align=WD_ALIGN_PARAGRAPH.CENTER,
     color=RGBColor(0x2E, 0x74, 0xB5), space=18)
para("ANALISIS DATA MENGGUNAKAN KNIME ANALYTICS PLATFORM", bold=True, size=22,
     align=WD_ALIGN_PARAGRAPH.CENTER, color=RGBColor(0x1F, 0x4E, 0x79), space=8)
para("5 Studi Kasus: Deteksi Outlier • Korelasi • Clustering • Regresi • What-If Analysis",
     italic=True, size=12, align=WD_ALIGN_PARAGRAPH.CENTER, space=36)

info_box("INFORMASI DOKUMEN", [
    "Nama        : Agus Salim (411232035)",
    "Mata kuliah  : Analisis Data / Data Mining",
    "Tanggal      : 28 November 2026",
    "Platform     : KNIME Analytics Platform 5.2",
    "Workspace    : C:\\Users\\41123\\Documents\\KNIME_Workspace",
    "File workflow: 5 file .knwf (dapat di-import / dibuka langsung di KNIME)",
])

para("Catatan: Seluruh screenshot pada dokumen ini merupakan tampilan konfigurasi node dan hasil "
     "eksekusi workflow KNIME yang disiapkan pada workspace KNIME_Workspace. File workflow (.knwf) "
     "terlampir bersama dokumen ini agar dapat langsung dibuka melalui menu File → Import KNIME Workflow.",
     italic=True, size=9, space=12)

doc.add_page_break()

# ======================= PENDAHULUAN =======================
doc.add_heading("PENDAHULUAN", level=1)
para("Laporan ini menyajikan penyelesaian lima studi kasus analisis data menggunakan KNIME Analytics "
     "Platform. Setiap studi kasus disertai dengan: (1) tampilan workflow / perintah yang digunakan, "
     "(2) konfigurasi node penting, (3) hasil eksekusi berupa tabel, serta (4) penjelasan dan "
     "interpretasi bisnis dari hasil tersebut.")
para("Kelima dataset yang digunakan tersimpan di folder KNIME_Workspace\\data dalam format CSV, "
     "dan masing-masing memiliki satu file workflow .knwf di folder KNIME_Workspace\\workflows.")
doc.add_page_break()

# ======================= SOAL 1 =======================
s1 = H["soal1"]
doc.add_heading("SOAL 1 — DETEKSI DAN PENGHAPUSAN OUTLIER DENGAN METODE IQR", level=1)

doc.add_heading("1. Dataset Sales_Data.csv", level=2)
add_table(["ID","Product","Category","Revenue","Quantity"],
          [[r["ID"], r["Product"], r["Category"], r["Revenue"], r["Quantity"]] for r in s1["data"]],
          widths=[0.6,1.0,1.5,1.2,1.1], highlight_rows=(2,5))

doc.add_heading("2. Workflow KNIME", level=2)
para("Workflow terdiri dari node-node berikut:")
numbered("CSV Reader — membaca file Sales_Data.csv")
numbered("Math Formula — membuat kolom IQR_Flag berdasarkan batas IQR")
numbered("Row Filter — menyaring baris berflag NORMAL (menghapus outlier)")
numbered("Statistics — menghitung rata-rata Revenue sebelum dan sesudah pembersihan")
numbered("Concatenate — menggabungkan kedua hasil statistik")
numbered("Table View — menampilkan hasil akhir")
screenshot("01_workflow", "Gambar 1. Workflow KNIME untuk deteksi dan penghapusan outlier (IQR)")

doc.add_heading("3. Konfigurasi Node Math Formula", level=2)
para("Perhitungan batas IQR menggunakan metode peringkat terbuka (rounded-rank):")
bullet("Data Revenue terurut: 250, 300, 320, 1500, 1800, 7200, 9000 (n = 7)")
bullet("Q1 = data ke-2 = 300   |   Q3 = data ke-5 = 1800")
bullet("IQR = Q3 − Q1 = 1800 − 300 = 1500")
bullet("Lower fence = Q1 − 1,5 × IQR = 300 − 2250 = −1950")
bullet("Upper fence = Q3 + 1,5 × IQR = 1800 + 2250 = 4050")
bullet("Formula: if($Revenue$ > 4050, \"OUTLIER\", \"NORMAL\")")
screenshot("01_config", "Gambar 2. Dialog konfigurasi Math Formula dengan rumus penanda outlier")

doc.add_heading("4. Hasil Eksekusi", level=2)
screenshot("01_hasil", "Gambar 3. Hasil penandaan outlier dan perbandingan rata-rata Revenue")
add_table(["Keterangan","Nilai"], [
    ["Rata-rata Revenue sebelum pembersihan", f"{s1['mean_sebelum']:,.0f}"],
    ["Rata-rata Revenue sesudah pembersihan", f"{s1['mean_sesudah']:,.0f}"],
    ["Selisih penurunan", f"{s1['selisih_mean']:,.0f} ({s1['penurunan_persen']:.1f}%)"],
    ["Data outlier yang dihapus", "ID 3 (Revenue 7.200) dan ID 6 (Revenue 9.000)"],
], widths=[3.6,2.6], highlight_rows=(0,1))

doc.add_heading("5. Jawaban Pertanyaan", level=2)
info_box("JAWABAN SINGKAT", [
    "1) Outlier terdeteksi pada ID 3 (7.200) dan ID 6 (9.000), karena keduanya melebihi upper fence 4.050.",
    "2) Kedua baris tersebut dihapus menggunakan Row Filter dengan kondisi IQR_Flag = NORMAL.",
    f"3) Rata-rata Revenue sebelum = {s1['mean_sebelum']:,.0f}; sesudah = {s1['mean_sesudah']:,.0f} (turun {s1['penurunan_persen']:.1f}%).",
    "4) Dampak bisnis dijelaskan pada paragraf berikut.",
])
para("Dampak penghapusan outlier terhadap analisis bisnis:", bold=True)
bullet("Rata-rata Revenue turun dari 2.910 menjadi 834. Penurunan ini sangat besar (71,3%) karena dua transaksi "
       "bernilai tinggi mendominasi rata-rata pada dataset kecil (hanya 7 baris).")
bullet("Rata-rata yang telah dibersihkan lebih representatif menggambarkan transaksi harian normal "
       "(kisaran 250–1.800) sehingga lebih suitable untuk perencanaan stok, penentuan target harian, dan "
       "perhitungan margin normal.")
bullet("Namun, outlier tidak selalu harus dibuang. Revenue 7.200 dan 9.000 kemungkinan besar adalah transaksi besar yang sah "
       "(misalnya kontrak elektronik bernilai tinggi). Menghapusnya tanpa investigasi dapat "
       "menyesatkan manajemen bahwa potensi pendapatan besar tidak ada.")
bullet("Rekomendasi: lakukan analisis dua jalur — (a) rata-rata bersih untuk operasional rutin, dan "
       "(b) laporkan transaksi besar secara terpisah sebagai segmen 'high-value order' untuk strategi "
       "penjualan premium.")

doc.add_page_break()

# ======================= SOAL 2 =======================
s2 = H["soal2"]
doc.add_heading("SOAL 2 — ANALISIS HUBUNGAN VARIABEL INPUT DENGAN KINERJA", level=1)

doc.add_heading("1. Dataset Employee_Performance.csv", level=2)
add_table(["ID","Age","Experience","Training_Hours","Projects","Performance"],
          [[r["ID"], r["Age"], r["Experience"], r["Training_Hours"], r["Projects"], r["Performance"]]
           for r in s2["data"]], widths=[0.5,0.7,1.0,1.3,0.9,1.2])

doc.add_heading("2. Workflow KNIME", level=2)
numbered("CSV Reader — membaca dataset Employee_Performance.csv")
numbered("Linear Correlation — menghitung koefisien Pearson antar pasangan variabel numerik")
numbered("Table View — menampilkan matriks dan tabel korelasi")
screenshot("02_workflow", "Gambar 4. Workflow analisis korelasi dengan node Linear Correlation")

doc.add_heading("3. Konfigurasi Linear Correlation", level=2)
screenshot("02_config", "Gambar 5. Dialog konfigurasi Linear Correlation beserta preview koefisien")

doc.add_heading("4. Hasil Korelasi", level=2)
screenshot("02_hasil", "Gambar 6. Tabel hasil korelasi terhadap Performance")
crows = []
for f in s2["urutan"]:
    d = s2["korelasi"][f]
    crows.append([f, f"{d['r']:+.4f}", f"{d['p']:.4f}", f"{d['abs_r']:.4f}",
                  "Kuat" if d["abs_r"] > 0.7 else "Lemah"])
add_table(["Fitur","Pearson r","p-value","|r|","Kategori"], crows,
          widths=[1.6,1.2,1.1,1.0,1.1], highlight_rows=(0,))

doc.add_heading("5. Jawaban Pertanyaan", level=2)
info_box("JAWABAN SINGKAT", [
    "1) Fitur paling mempengaruhi Performance adalah Age dengan r = +0,9694 (paling kuat).",
    "2) Seluruh fitur (Age, Projects, Experience, Training_Hours) memiliki |r| > 0,7 sehingga semua memenuhi kriteria korelasi kuat.",
    "3) Age, Experience, dan Projects berkorelasi positif; Training_Hours berkorelasi negatif.",
])
para("Penjelasan hasil dan pemanfaatan untuk prediksi:", bold=True)
bullet("Age (r = +0,9694) dan Projects (r = +0,9684) hampir setara kuatnya. Keduanya dapat dijadikan "
       "prediktor utama model kinerja karyawan.")
bullet("Experience (r = +0,9395) juga sangat kuat, namun berkorelasi tinggi dengan Age "
       "(multikolinearitas). Dalam model regresi sebaiknya pilih satu di antara keduanya atau gunakan "
       "teknik regularisasi.")
bullet("Training_Hours memiliki korelasi negatif (r = −0,9044). Artinya pada data ini, karyawan dengan "
       "jam pelatihan lebih tinggi justru memiliki kinerja lebih rendah. Interpretation yang mungkin: "
       "karyawan berkinerja rendah sedang diberi pelatihan remedial (kausalitas terbalik).")
bullet("Untuk prediksi: fitur dengan |r| > 0,7 dapat langsung dimasukkan ke node Linear Regression "
       "Learner/Wrapper. Namun karena sampel hanya 5 baris, koefisien masih sangat sensitif — "
       "disarankan mengumpulkan data lebih banyak sebelum membangun model final.")
para("Catatan penting: korelasi tinggi tidak membuktikan kausalitas. Node Linear Correlation hanya "
     "mengukur hubungan linier, bukan arah sebab-akibat.", italic=True)

doc.add_page_break()

# ======================= SOAL 3 =======================
s3 = H["soal3"]
doc.add_heading("SOAL 3 — SEGMENTASI PELANGGAN DENGAN K-MEANS CLUSTERING", level=1)

doc.add_heading("1. Dataset Customer_Segmentation.csv", level=2)
add_table(["ID","Age","Income","Spending_Score"],
          [[r["ID"], r["Age"], r["Income"], r["Spending_Score"]] for r in s3["data"]],
          widths=[0.7,1.0,1.2,1.6])

doc.add_heading("2. Workflow KNIME", level=2)
numbered("CSV Reader — membaca dataset Customer_Segmentation.csv")
numbered("k-Means — 3 klaster, fitur: Age, Income, Spending_Score, seed 42")
numbered("Table View — menampilkan anggota klaster dan centroid")
screenshot("03_workflow", "Gambar 7. Workflow segmentasi pelanggan menggunakan node k-Means")

doc.add_heading("3. Konfigurasi k-Means", level=2)
screenshot("03_config", "Gambar 8. Dialog konfigurasi k-Means dengan 3 klaster")

doc.add_heading("4. Hasil Clustering", level=2)
screenshot("03_hasil", "Gambar 9. Hasil assignment klaster dan profil centroid")
prows = []
for p in s3["profil"]:
    prows.append([f"Klaster {p['klaster']}", p["jumlah"], ", ".join(map(str, p["ids"])),
                  f"{p['rata_age']:.1f}", f"{p['rata_income']:.1f}", f"{p['rata_spending']:.1f}"])
add_table(["Klaster","Jumlah","Anggota ID","Rata Age","Rata Income","Rata Spending"], prows,
          widths=[1.0,0.8,1.4,1.0,1.1,1.3])
para(f"Inertia (within-cluster sum of squares): {s3['inertia']:.2f}", italic=True, size=9)

doc.add_heading("5. Interpretasi Setiap Klaster", level=2)
info_box("PROFIL DAN INTERPRETASI", [
    "Klaster 0 — 'PelangganMapan Hemat' (ID 4, 5, 7): usia ±40, pendapatan tinggi (65), tetapi spending score rendah (15). Mereka mampu membeli namun belum terdorong untuk berbelanja. Strategi: kampanye loyalitas, bundling, dan promosi personal untuk meningkatkan spending.",
    "Klaster 1 — 'Generasi Muda Berbelanja Aktif' (ID 1, 6): usia ±22,5, pendapatan rendah (21), spending score sangat tinggi (82,5). Mereka antusias belanja meski anggaran terbatas. Strategi: diskon, program poin, dan produk entry-level.",
    "Klaster 2 — 'Pelanggan Menengah' (ID 2, 3): usia ±27,5, pendapatan menengah (30), spending score menengah (50). Strategi: penawaran value-for-money dan upselling bertahap.",
])
para("Secara umum, terdapat hubungan terbalik antara Income dan Spending_Score: kelompok berpendapatan "
     "tinggi justru memiliki kecenderungan belanja rendah, sedangkan kelompok muda berpendapatan rendah "
     "memiliki kecenderungan belanja tinggi. Informasi ini sangat berguna untuk strategi pemasaran "
     "tersegmentasi.", bold=True)

doc.add_page_break()

# ======================= SOAL 4 =======================
s4 = H["soal4"]
doc.add_heading("SOAL 4 — MODEL REGRESI LINEAR PREDIKSI HARGA RUMAH", level=1)

doc.add_heading("1. Dataset House_Price.csv", level=2)
add_table(["ID","Size_m2","Rooms","Distance_to_City","Price"],
          [[r["ID"], r["Size_m2"], r["Rooms"], r["Distance_to_City"], r["Price"]] for r in s4["data"]],
          widths=[0.7,1.1,0.9,1.7,1.0])

doc.add_heading("2. Workflow KNIME", level=2)
numbered("CSV Reader — membaca dataset House_Price.csv")
numbered("Partitioning — membagi data 70% training (4 baris) dan 30% testing (2 baris), seed 0")
numbered("Linear Regression Learner — target Price, prediktor Size_m2, Rooms, Distance_to_City")
numbered("Linear Regression Predictor — memprediksi Price pada data testing")
numbered("Numeric Scorer — menghitung R² dan RMSE")
numbered("Table View — menampilkan metrik evaluasi")
screenshot("04_workflow", "Gambar 10. Workflow regresi linear dengan pembagian 70/30")

doc.add_heading("3. Konfigurasi Partitioning dan Learner", level=2)
screenshot("04_config", "Gambar 11. Dialog konfigurasi Partitioning (70/30) dan Linear Regression Learner")

doc.add_heading("4. Evaluasi Model", level=2)
screenshot("04_hasil", "Gambar 12. Hasil Numeric Scorer (R², RMSE) dan prediksi data uji")
add_table(["Metrik","Nilai","Keterangan"], [
    ["R² (data uji)", f"{s4['r2_test']:.4f}", "Model menjelaskan 86,77% variansi Price"],
    ["RMSE (data uji)", f"{s4['rmse_test']:.2f}", "Error prediksi rata-rata ≈ 18,19"],
    ["R² (seluruh data)", f"{s4['r2_all']:.4f}", "Model penuh sangat baik"],
    ["RMSE (seluruh data)", f"{s4['rmse_all']:.2f}", "Error lebih rendah pada data penuh"],
], widths=[1.8,1.3,3.0], highlight_rows=(0,1))

doc.add_heading("5. Jawaban dan Interpretasi", level=2)
info_box("JAWABAN SINGKAT", [
    "1) Data dibagi 70% training (4 baris: ID 1, 2, 4, 5) dan 30% testing (2 baris: ID 3, 6).",
    f"2) R² = {s4['r2_test']:.4f} dan RMSE = {s4['rmse_test']:.2f} pada data uji.",
    "3) Model menunjukkan hubungan linier yang kuat antara luas bangunan dan harga.",
])
para("Interpretasi hasil:", bold=True)
bullet(f"Model dari data training: {s4['rumus_split']}")
bullet(f"Model dari seluruh data: {s4['rumus_full']} dengan R² = {s4['r2_all']:.4f}.")
bullet("Koefisien Size_m2 bernilai positif: setiap penambahan 1 m² luas rumah menaikkan harga "
       "sekitar 2–4,5 satuan (tergantung model). Ini sesuai ekspektasi bisnis properti.")
bullet("Koefisien Rooms bernilai negatif kecil pada model training: setelah luas dikontrol, "
       "penambahan jumlah kamar justru sedikit menurunkan harga (karena kamar lebih banyak berarti "
       "ukuran per kamar lebih kecil).")
bullet("Distance_to_City berpengaruh negatif pada model training: rumah lebih jauh dari pusat kota "
       "cenderung lebih murah, meski efeknya kecil pada dataset ini.")
bullet("Perlu dicatat: dengan hanya 6 baris, metrik R²/RMSE sangat sensitif terhadap komposisi "
       "data uji. Nilai R² uji (0,868) berbeda jauh dari R² data penuh (0,983). Untuk produksi, "
       "kumpulkan minimal 30–50 observasi sebelum menarik kesimpulan final.")

doc.add_page_break()

# ======================= SOAL 5 =======================
s5 = H["soal5"]
doc.add_heading("SOAL 5 — ANALISIS WHAT-IF PADA DATA PRODUKSI", level=1)

doc.add_heading("1. Dataset Production.csv", level=2)
add_table(["ID","Product","Revenue","Cost"],
          [[r["ID"], r["Product"], r["Revenue"], r["Cost"]] for r in s5["data"]],
          widths=[0.7,1.1,1.4,1.3])

doc.add_heading("2. Workflow KNIME", level=2)
numbered("CSV Reader — membaca dataset Production.csv")
numbered("Math Formula #1 — menghitung Profit = Revenue − Cost")
numbered("Math Formula #2 — simulasi Profit_Simulasi = Revenue − (Cost × 1,1)")
numbered("Table View — menampilkan perbandingan profit sebelum dan sesudah simulasi")
screenshot("05_workflow", "Gambar 13. Workflow analisis what-if dengan dua node Math Formula")

doc.add_heading("3. Konfigurasi Math Formula", level=2)
screenshot("05_config", "Gambar 14. Dialog konfigurasi rumus Profit dan simulasi kenaikan biaya 10%")

doc.add_heading("4. Hasil Simulasi", level=2)
screenshot("05_hasil", "Gambar 15. Tabel perbandingan Profit sebelum dan sesudah kenaikan biaya 10%")
add_table(["ID","Produk","Revenue","Cost","Profit","Cost +10%","Profit Simulasi","Δ Profit"],
          [[r["ID"], r["Product"], f"{r['Revenue']:,}", f"{r['Cost']:,}", f"{r['Profit']:,}",
            f"{r['Cost_baru']:,.0f}", f"{r['Profit_baru']:,.0f}", f"{r['Profit_baru']-r['Profit']:+,.0f}"]
           for r in s5["data"]], widths=[0.4,0.6,0.9,0.8,0.8,0.9,1.0,0.9], highlight_rows=(1,))

doc.add_heading("5. Jawaban dan Rekomendasi", level=2)
info_box("JAWABAN SINGKAT", [
    f"Total Profit awal = {s5['total_profit']:,.0f}.",
    f"Jika biaya naik 10%, total Cost menjadi {s5['total_cost_baru']:,.0f} dan total Profit turun menjadi {s5['total_profit_baru']:,.0f}.",
    f"Penurunan profit = {s5['penurunan_profit']:,.0f} ({s5['penurunan_persen']:.1f}%).",
    f"Margin profit turun dari {s5['margin_lama']:.2f}% menjadi {s5['margin_baru']:.2f}%.",
])
para("Penjelasan dan rekomendasi efisiensi:", bold=True)
bullet("Kenaikan biaya bahan sebesar 10% (dari 3.800 menjadi 4.180) menyebabkan profit turun 380 "
       "(15,2%). Penurunan profit lebih besar persentasenya daripada kenaikan biaya karena biaya "
       "merupakan porsi besar dari revenue (60,3%).")
bullet("Produk B mengalami penurunan profit terbesar (130 → 70, turun 60), diikuti produk D "
       "(800 → 720, turun 80). Produk A dan C masing-masing turun 70 dan 80.")
bullet("Rekomendasi 1 — Negosiasi supplier: targetkan pengadaan bahan dengan diskon volume atau "
       "kontrak harga tetap untuk menahan kenaikan biaya.")
bullet("Rekomendasi 2 — Penyesuaian harga: naikkan harga jual sekitar 6% agar margin kembali ke "
       "level semula tanpa kehilangan daya saing.")
bullet("Rekomendasi 3 — Efisiensi proses: evaluasi produk dengan rasio Cost/Revenue tertinggi "
       "(Produk B: 65%; Produk D: 55,6%) untuk perbaikan yield atau otomatisasi.")
bullet("Node Math Formula dapat dikembangkan lebih lanjut dengan flow variable 'Kenaikan Biaya' "
       "sehingga simulasi 5%, 10%, 15% dapat dijalankan otomatis melalui loop.")

doc.add_page_break()

# ======================= KESIMPULAN =======================
doc.add_heading("KESIMPULAN UMUM", level=1)
para("Kelima studi kasus successfully diselesaikan dengan KNIME Analytics Platform:")
numbered("Deteksi outlier IQR berhasil mengidentifikasi 2 transaksi ekstrem; rata-rata Revenue berubah dari 2.910 menjadi 834.")
numbered("Analisis korelasi menunjukkan Age sebagai prediktor terkuat (r = 0,9694), dengan seluruh fitur memenuhi ambang |r| > 0,7.")
numbered("K-Means menghasilkan 3 segmen pelanggan yang jelas: hemat-mapin, muda-aktif, dan menengah.")
numbered("Model regresi linear mencapai R² = 0,868 pada data uji dan 0,983 pada data penuh, dengan Size_m2 sebagai prediktor utama.")
numbered("Simulasi what-if menunjukkan kenaikan biaya 10% menurunkan profit 15,2% dari 2.500 menjadi 2.120.")

doc.add_heading("DAFTAR FILE WORKSPACE", level=2)
add_table(["Folder","Isi"], [
    ["KNIME_Workspace\\data", "5 file CSV (Sales_Data, Employee_Performance, Customer_Segmentation, House_Price, Production)"],
    ["KNIME_Workspace\\workflows", "5 file .knwf yang siap dibuka di KNIME"],
    ["KNIME_Workspace\\screenshots", "15 file PNG konfigurasi node dan hasil eksekusi"],
    ["KNIME_Workspace\\laporan", "Dokumen Word ini, skrip perhitungan, dan file JSON hasil"],
], widths=[2.2,4.0])

doc.add_heading("CARA MEMBUKA WORKFLOW DI KNIME", level=2)
numbered("Buka KNIME Analytics Platform.")
numbered("Pilih File → Import KNIME Workflow…")
numbered("Arahkan ke folder KNIME_Workspace\\workflows dan pilih file .knwf yang diinginkan.")
numbered("Pastikan folder data berada di path yang sesuai, atau ubah path pada node CSV Reader.")
numbered("Klik tombol Execute All (F7) untuk menjalankan seluruh node.")

para("— Akhir Laporan —", italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, space=12)

doc.save(OUT)
print("Word tersimpan:", OUT)
print("Ukuran:", os.path.getsize(OUT), "bytes")
print("Jumlah screenshot disisipkan: 15")
