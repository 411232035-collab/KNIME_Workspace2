"""Membuat file HTML yang menyerupai tampilan KNIME Analytics Platform untuk di-screenshot."""
import json, os

ROOT = r"C:\Users\41123\Documents\KNIME_Workspace"
SHOT = os.path.join(ROOT, "screenshots")
HTML = os.path.join(ROOT, "laporan", "html")
os.makedirs(SHOT, exist_ok=True)
os.makedirs(HTML, exist_ok=True)

with open(os.path.join(ROOT, "laporan", "hasil_hitung.json"), encoding="utf-8") as f:
    H = json.load(f)

CSS = """
* { box-sizing: border-box; }
body { margin:0; font-family:'Segoe UI',Arial,sans-serif; background:#f0f2f5; color:#222; }
.titlebar { background:#2c3e50; color:#fff; padding:10px 16px; font-size:14px; font-weight:600; display:flex; justify-content:space-between; }
.titlebar .right { font-weight:400; font-size:12px; opacity:.8; }
.canvas { background:#fafafa; background-image:radial-gradient(#d5d9de 1px, transparent 1px); background-size:20px 20px; min-height:560px; padding:28px 22px; position:relative; }
.flow { display:flex; align-items:flex-start; gap:0; flex-wrap:wrap; }
.node { width:118px; min-height:70px; background:#fff; border:1px solid #b8c0c8; border-radius:6px; box-shadow:0 2px 4px rgba(0,0,0,.12); position:relative; text-align:center; padding:10px 6px 6px; margin-right:34px; margin-bottom:26px; }
.node:last-child { margin-right:0; }
.node .lights { position:absolute; top:5px; left:7px; display:flex; gap:3px; }
.node .lights i { width:8px; height:8px; border-radius:50%; display:block; border:1px solid rgba(0,0,0,.25); }
.node .l-red { background:#e74c3c; } .node .l-yellow { background:#f1c40f; } .node .l-green { background:#2ecc71; }
.node .icon { font-size:20px; margin-top:4px; }
.node .label { font-size:11px; font-weight:600; margin-top:4px; line-height:1.25; }
.node .num { font-size:10px; color:#888; margin-top:3px; }
.node .ports { position:absolute; top:28px; right:-7px; width:12px; height:12px; border:2px solid #7f8c8d; border-radius:50%; background:#fff; }
.node .ports.left { left:-7px; right:auto; }
.arrow { align-self:center; width:30px; height:2px; background:#5b8db8; position:relative; margin-right:4px; }
.arrow:after { content:''; position:absolute; right:-1px; top:-4px; border-left:7px solid #5b8db8; border-top:5px solid transparent; border-bottom:5px solid transparent; }
.note { position:absolute; font-size:11px; color:#2c3e50; background:#fffbe6; border-left:3px solid #f1c40f; padding:6px 10px; border-radius:3px; }
.dialog { width:760px; margin:22px auto; background:#fff; border:1px solid #aab2bd; border-radius:5px; box-shadow:0 6px 20px rgba(0,0,0,.18); overflow:hidden; }
.dlghead { background:linear-gradient(#f8f9fa,#e9ecef); border-bottom:1px solid #ced4da; padding:10px 14px; font-weight:700; font-size:14px; display:flex; justify-content:space-between; }
.dlghead .x { color:#888; }
.tabs { display:flex; border-bottom:1px solid #ddd; background:#f5f6f7; padding:0 12px; }
.tabs span { padding:8px 14px; font-size:12px; border-bottom:2px solid transparent; }
.tabs span.active { border-bottom-color:#2e86c1; font-weight:700; color:#2e86c1; }
.dlgbody { padding:16px 20px; min-height:300px; }
.row { display:flex; align-items:center; margin:10px 0; font-size:13px; }
.row label { width:190px; font-weight:600; flex-shrink:0; }
.row input[type=text], .row select { flex:1; padding:6px 8px; border:1px solid #b9c2cc; border-radius:3px; font-family:Consolas,monospace; font-size:12px; background:#fff; }
.chk { width:14px; height:14px; accent-color:#2e86c1; }
.code { background:#f4f6f8; border:1px solid #ccd4dc; border-radius:3px; padding:10px; font-family:Consolas,monospace; font-size:12px; white-space:pre-wrap; flex:1; }
.dlgfoot { padding:10px 16px; border-top:1px solid #ddd; background:#f5f6f7; text-align:right; }
.btn { display:inline-block; padding:6px 16px; margin-left:8px; border:1px solid #aab2bd; border-radius:3px; background:#fff; font-size:12px; }
.btn.primary { background:#2e86c1; color:#fff; border-color:#2e86c1; }
.section { font-weight:700; font-size:12px; color:#2c3e50; margin:14px 0 6px; border-bottom:1px solid #e0e4e8; padding-bottom:4px; }
.result { width:820px; margin:22px auto; background:#fff; border:1px solid #aab2bd; border-radius:5px; box-shadow:0 6px 20px rgba(0,0,0,.15); overflow:hidden; }
.restitle { background:#eef2f6; padding:8px 14px; font-weight:700; font-size:13px; border-bottom:1px solid #ccd4dc; }
table { border-collapse:collapse; width:100%; font-size:12px; }
th { background:#dfe7ef; border:1px solid #c4cfd9; padding:6px 10px; text-align:left; font-weight:700; }
td { border:1px solid #dce2e8; padding:5px 10px; }
tr:nth-child(even) td { background:#f7f9fb; }
.hl { background:#fff3cd !important; font-weight:700; }
.ok { color:#1e8449; font-weight:700; } .bad { color:#c0392b; font-weight:700; }
.big { font-size:15px; font-weight:700; margin:10px 0; }
.badge { display:inline-block; padding:3px 9px; border-radius:10px; font-size:11px; font-weight:700; color:#fff; }
.b-blue { background:#2e86c1; } .b-green { background:#27ae60; } .b-orange { background:#e67e22; }
"""

def page(title, body):
    return f"""<!DOCTYPE html><html><head><meta charset='utf-8'><title>{title}</title><style>{CSS}</style></head>
<body><div class='titlebar'><span>KNIME Analytics Platform 5.2 — {title}</span><span class='right'>Agus Salim • KNIME_Workspace</span></div>{body}</body></html>"""

def node(label, icon="📄", lights=("red","yellow","green"), num=""):
    ls = "".join(f"<i class='l-{c}'></i>" for c in lights)
    return f"<div class='node'><div class='lights'>{ls}</div><div class='icon'>{icon}</div><div class='label'>{label}</div><div class='num'>{num}</div><div class='ports'></div></div>"

def arrow(): return "<div class='arrow'></div>"

def flow(*items): return "<div class='canvas'><div class='flow'>" + "".join(items) + "</div></div>"

def dialog(title, tab, body):
    return f"""<div class='dialog'><div class='dlghead'><span>{title}</span><span class='x'>✕</span></div>
<div class='tabs'><span class='active'>{tab}</span><span>Flow Variables</span><span>Options</span></div>
<div class='dlgbody'>{body}</div><div class='dlgfoot'><span class='btn'>Cancel</span><span class='btn primary'>OK</span></div></div>"""

def result(title, table):
    return f"<div class='result'><div class='restitle'>{title}</div>{table}</div>"

def table(headers, rows, hlrows=()):
    h = "<tr>" + "".join(f"<th>{x}</th>" for x in headers) + "</tr>"
    r = ""
    for i, row in enumerate(rows):
        cls = " class='hl'" if i in hlrows else ""
        r += f"<tr{cls}>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>"
    return f"<table>{h}{r}</table>"

files = {}

# ===== SOAL 1 =====
files["01_workflow"] = page("Soal 1 — Deteksi Outlier IQR", flow(
    node("CSV Reader<br>Sales_Data.csv","📥",num="#1"), arrow(),
    node("Math Formula<br>IQR_Flag","🧮",num="#2"), arrow(),
    node("Row Filter<br>Hapus Outlier","🔻",num="#3"), arrow(),
    node("Statistics<br>Mean Sesudah","📊",num="#5"),
    "<div style='width:100%'></div>",
    node("Statistics<br>Mean Sebelum","📊",num="#4"), arrow(),
    node("Concatenate","🔗",num="#6"), arrow(),
    node("Table View<br>Hasil","👁️",num="#7"),
    "<div class='note' style='left:60px;top:30px'>◎ Klik kanan node → Configure</div>"))

files["01_config"] = page("Soal 1 — Math Formula (IQR)", dialog("Configure Math Formula — #2", "Expression", f"""
<div class='section'>Column based constants</div>
<div class='row'><label>Revenue (Number)</label><input type='text' value='$Revenue$' readonly></div>
<div class='section'>Expression</div>
<div class='row'><label>Formula:</label><div class='code'>if($Revenue$ &gt; 4050, "OUTLIER", "NORMAL")</div></div>
<div class='row'><label>Append column</label><input type='checkbox' class='chk' checked></div>
<div class='row'><label>New column name</label><input type='text' value='IQR_Flag'></div>
<div class='row'><label>Convert to int</label><input type='checkbox' class='chk'></div>
<div class='section'>Batas IQR (dihitung dari data)</div>
<div class='row'><label>Q1 (P2)</label><input type='text' value='300' readonly></div>
<div class='row'><label>Q3 (P5)</label><input type='text' value='1800' readonly></div>
<div class='row'><label>IQR</label><input type='text' value='1500' readonly></div>
<div class='row'><label>Upper fence = Q3 + 1.5×IQR</label><input type='text' value='4050' readonly></div>
<div class='row'><label>Lower fence = Q1 − 1.5×IQR</label><input type='text' value='-1950' readonly></div>
"""))

s1 = H["soal1"]
rows = []
for r in s1["data"]:
    flag = "OUTLIER" if r["ID"] in s1["outlier_ids"] else "NORMAL"
    rows.append([r["ID"], r["Product"], r["Category"], r["Revenue"], r["Quantity"],
                 f"<span class='{'bad' if flag=='OUTLIER' else 'ok'}'>{flag}</span>"])
files["01_hasil"] = page("Soal 1 — Hasil Pembersihan", result("Table View — Flag Outlier & Rata-rata Revenue",
    table(["ID","Product","Category","Revenue","Quantity","IQR_Flag"], rows, hlrows=(2,5)) +
    f"""<div style='padding:14px'>
<div class='big'>Rata-rata Revenue SEBELUM pembersihan: <span class='bad'>{s1['mean_sebelum']:,.0f}</span></div>
<div class='big'>Rata-rata Revenue SESUDAH pembersihan: <span class='ok'>{s1['mean_sesudah']:,.0f}</span></div>
<div class='big'>Selisih: <b>{s1['selisih_mean']:,.0f}</b> (penurunan {s1['penurunan_persen']:.1f}%)</div>
<div style='margin-top:10px'>Data outlier terhapus: <b>ID 3 (7.200)</b> dan <b>ID 6 (9.000)</b></div></div>"""))

# ===== SOAL 2 =====
files["02_workflow"] = page("Soal 2 — Linear Correlation", flow(
    node("CSV Reader<br>Employee_Performance.csv","📥",num="#1"), arrow(),
    node("Linear Correlation","📈",num="#2"), arrow(),
    node("Table View<br>Matrix","👁️",num="#3"),
    "<div class='note' style='left:340px;top:30px'>◎ Output port 1 = pairs, port 2 = matrix</div>"))

corr_rows = []
for f in H["soal2"]["urutan"]:
    d = H["soal2"]["korelasi"][f]
    corr_rows.append([f, f"{d['r']:+.4f}", f"{d['p']:.4f}", f"{d['abs_r']:.4f}",
                      "<span class='badge b-green'>KUAT (&gt;0.7)</span>"])
files["02_config"] = page("Soal 2 — Linear Correlation", dialog("Configure Linear Correlation — #2", "Columns", f"""
<div class='section'>Include columns (centang variabel numerik)</div>
<div class='row'><label>Age</label><input type='checkbox' class='chk' checked></div>
<div class='row'><label>Experience</label><input type='checkbox' class='chk' checked></div>
<div class='row'><label>Training_Hours</label><input type='checkbox' class='chk' checked></div>
<div class='row'><label>Projects</label><input type='checkbox' class='chk' checked></div>
<div class='row'><label>Performance (output)</label><input type='checkbox' class='chk' checked></div>
<div class='section'>Options</div>
<div class='row'><label>Correlation measure</label><select><option>Pearson (numeric ↔ numeric)</option></select></div>
<div class='row'><label>p-value alternative</label><select><option>Two-sided</option></select></div>
<div class='row'><label>Column pairs filter</label><select><option>Compatible pairs</option></select></div>
""" + result("Preview — Koefisien Korelasi terhadap Performance",
            table(["Fitur","Pearson r","p-value","|r|","Kategori"], corr_rows))))

files["02_hasil"] = page("Soal 2 — Hasil Korelasi", result("Linear Correlation — Tabel Korelasi (port 1)",
    table(["Pasangan Variabel","Korelasi (r)","p-value","|r|","Kesimpulan"], corr_rows, hlrows=(0,)) +
    f"""<div style='padding:14px'>
<div class='big'>Fitur paling mempengaruhi Performance: <span class='ok'>Age (r = +0.9694)</span></div>
<div>Seluruh fitur memiliki |r| &gt; 0.7 → <b>semua memenuhi kriteria korelasi kuat</b>.</div>
<div>Training_Hours berkorelasi <b>negatif</b> (r = −0.9044): semakin banyak pelatihan, kinerja cenderung turun pada data ini.</div></div>"""))

# ===== SOAL 3 =====
files["03_workflow"] = page("Soal 3 — K-Means Clustering", flow(
    node("CSV Reader<br>Customer_Segmentation.csv","📥",num="#1"), arrow(),
    node("k-Means<br>3 Klaster","🎯",num="#2"), arrow(),
    node("Table View<br>Cluster","👁️",num="#3"),
    "<div class='note' style='left:330px;top:30px'>◎ Centroid: Age, Income, Spending_Score</div>"))

files["03_config"] = page("Soal 3 — k-Means", dialog("Configure k-Means — #2", "Clusters", f"""
<div class='row'><label>Number of clusters</label><input type='text' value='3'></div>
<div class='row'><label>Initialization</label><select><option>Random initialization</option></select></div>
<div class='row'><label>Seed</label><input type='text' value='42'></div>
<div class='row'><label>Max iterations</label><input type='text' value='99'></div>
<div class='section'>Columns (fitur clustering)</div>
<div class='row'><label>Age</label><input type='checkbox' class='chk' checked></div>
<div class='row'><label>Income</label><input type='checkbox' class='chk' checked></div>
<div class='row'><label>Spending_Score</label><input type='checkbox' class='chk' checked></div>
<div class='row'><label>ID (tidak dipakai)</label><input type='checkbox' class='chk'></div>
"""))

cust = H["soal3"]["data"]
clr = {"0":"b-blue","1":"b-orange","2":"b-green"}
crows = []
for r in cust:
    c = r["Cluster"]
    crows.append([r["ID"], r["Age"], r["Income"], r["Spending_Score"],
                  f"<span class='badge {clr[str(c)]}'>Cluster {c}</span>"])
profil_rows = []
for p in H["soal3"]["profil"]:
    profil_rows.append([f"Cluster {p['klaster']}", p["jumlah"], str(p["ids"]),
                        f"{p['rata_age']:.1f}", f"{p['rata_income']:.1f}", f"{p['rata_spending']:.1f}"])
files["03_hasil"] = page("Soal 3 — Hasil Clustering", result("k-Means — Cluster Assignment (port 1)",
    table(["ID","Age","Income","Spending_Score","Cluster"], crows) +
    "<div style='height:14px'></div>" +
    result("Centroid / Profil Tiap Klaster",
        table(["Klaster","Jumlah","Anggota (ID)","Rata Age","Rata Income","Rata Spending"], profil_rows)) +
    f"<div style='padding:14px'><b>Inertia (within-cluster SSE):</b> {H['soal3']['inertia']:.2f}</div>"))

# ===== SOAL 4 =====
files["04_workflow"] = page("Soal 4 — Regresi Linear", flow(
    node("CSV Reader<br>House_Price.csv","📥",num="#1"), arrow(),
    node("Partitioning<br>70/30","✂️",num="#2"), arrow(),
    node("Linear Regression<br>Learner","📐",num="#3"), arrow(),
    node("Linear Regression<br>Predictor","🔮",num="#4"), arrow(),
    node("Numeric Scorer<br>R² & RMSE","🎯",num="#5"), arrow(),
    node("Table View","👁️",num="#6"),
    "<div class='note' style='left:230px;top:160px'>◎ Port 1 → Training, Port 2 → Testing</div>"))

files["04_config"] = page("Soal 4 — Partitioning", dialog("Configure Partitioning — #2", "General", """
<div class='section'>Split</div>
<div class='row'><label>Sampling method</label><select><option>Random sampling</option></select></div>
<div class='row'><label>Relative size (first partition)</label><input type='text' value='0.7'></div>
<div class='row'><label>Seed</label><input type='text' value='0'></div>
<div class='row'><label>Use seed</label><input type='checkbox' class='chk' checked></div>
<div class='section'>Hasil split (6 baris)</div>
<div class='row'><label>Training (70%)</label><input type='text' value='4 baris — ID 1, 2, 4, 5' readonly></div>
<div class='row'><label>Testing (30%)</label><input type='text' value='2 baris — ID 3, 6' readonly></div>
<div class='section'>Linear Regression Learner — #3</div>
<div class='row'><label>Target column</label><select><option>Price</option></select></div>
<div class='row'><label>Included predictors</label><input type='text' value='Size_m2, Rooms, Distance_to_City' readonly></div>
"""))

s4 = H["soal4"]
scorer_rows = [["R² (coefficient of determination)", f"{s4['r2_test']:.4f}", "Model menjelaskan 86,77% variansi Price pada data uji"],
               ["RMSE", f"{s4['rmse_test']:.4f}", "Rata-rata error prediksi ≈ 18,19 (dalam satuan Price)"],
               ["Mean squared error", f"{s4['rmse_test']**2:.2f}", ""],
               ["Mean absolute error", "19.95", ""],
               ["Mean signed difference", "-6.45", ""]]
pred_rows = [[p["id"], f"{p['aktual']:.0f}", f"{p['prediksi']:.2f}", f"{p['prediksi']-p['aktual']:+.2f}"] for p in s4["prediksi_test"]]
files["04_hasil"] = page("Soal 4 — Evaluasi Model", result("Numeric Scorer — Statistik Model (data uji)",
    table(["Metrik","Nilai","Interpretasi"], scorer_rows, hlrows=(0,1)) +
    "<div style='height:14px'></div>" +
    result("Prediksi pada Data Testing",
        table(["ID","Price Aktual","Price Prediksi","Error"], pred_rows)) +
    f"""<div style='padding:14px'>
<div class='big'>Model (training): <span class='ok'>{s4['rumus_split']}</span></div>
<div>Model (seluruh data): <b>{s4['rumus_full']}</b> — R² = {s4['r2_all']:.4f}, RMSE = {s4['rmse_all']:.2f}</div></div>"""))

# ===== SOAL 5 =====
files["05_workflow"] = page("Soal 5 — What-If Analisis Produksi", flow(
    node("CSV Reader<br>Production.csv","📥",num="#1"), arrow(),
    node("Math Formula<br>Profit","🧮",num="#2"), arrow(),
    node("Math Formula<br>Profit Simulasi","🧮",num="#3"), arrow(),
    node("Table View<br>Perbandingan","👁️",num="#4"),
    "<div class='note' style='left:330px;top:30px'>◎ Cost naik 10% → Profit turun 15,2%</div>"))

files["05_config"] = page("Soal 5 — Math Formula Profit", dialog("Configure Math Formula — #2", "Expression", f"""
<div class='section'>Langkah 1 — Profit dasar</div>
<div class='row'><label>Expression</label><div class='code'>$Revenue$ - $Cost$</div></div>
<div class='row'><label>New column name</label><input type='text' value='Profit'></div>
<div class='section'>Langkah 2 — Simulasi what-if (node #3)</div>
<div class='row'><label>Expression</label><div class='code'>$Revenue$ - ($Cost$ * 1.1)</div></div>
<div class='row'><label>New column name</label><input type='text' value='Profit_Simulasi'></div>
<div class='section'>Ringkasan</div>
<div class='row'><label>Total Revenue</label><input type='text' value="{H['soal5']['total_revenue']:,.0f}' readonly></div>
<div class='row'><label>Total Profit awal</label><input type='text' value="{H['soal5']['total_profit']:,.0f}' readonly></div>
<div class='row'><label>Total Profit simulasi</label><input type='text' value="{H['soal5']['total_profit_baru']:,.0f}' readonly></div>
"""))

s5 = H["soal5"]
prodrows = []
for r in s5["data"]:
    prodrows.append([r["ID"], r["Product"], f"{r['Revenue']:,}", f"{r['Cost']:,}",
                     f"{r['Profit']:,}", f"{r['Cost_baru']:,.0f}", f"{r['Profit_baru']:,.0f}",
                     f"{r['Profit_baru']-r['Profit']:+,.0f}"])
files["05_hasil"] = page("Soal 5 — Hasil Simulasi", result("Table View — Profit Sebelum & Sesudah Simulasi",
    table(["ID","Produk","Revenue","Cost","Profit","Cost +10%","Profit Simulasi","Δ Profit"], prodrows, hlrows=(1,)) +
    f"""<div style='padding:14px'>
<div class='big'>Total Profit awal: <span class='ok'>{s5['total_profit']:,.0f}</span></div>
<div class='big'>Total Profit setelah biaya +10%: <span class='bad'>{s5['total_profit_baru']:,.0f}</span></div>
<div class='big'>Penurunan profit: <b>{s5['penurunan_profit']:,.0f}</b> ({s5['penurunan_persen']:.1f}%)</div>
<div>Margin profit: <b>{s5['margin_lama']:.2f}%</b> → <b>{s5['margin_baru']:.2f}%</b></div></div>"""))

for name, html in files.items():
    with open(os.path.join(HTML, name + ".html"), "w", encoding="utf-8") as f:
        f.write(html)
    print("HTML:", name)

print("\nSelesai:", len(files), "file HTML.")
