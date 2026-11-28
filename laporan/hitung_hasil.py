"""Menghitung semua hasil analisis untuk 5 soal KNIME (versi final)."""
import json
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.cluster import KMeans
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_squared_error

BASE = r"C:\Users\41123\Documents\KNIME_Workspace\data"
hasil = {}

# ---------- SOAL 1: IQR Outlier (metode rounded-rank) ----------
sales = pd.read_csv(f"{BASE}/Sales_Data.csv")
rev_sorted = sorted(sales["Revenue"].tolist())
n = len(rev_sorted)
q1 = rev_sorted[round(0.25 * n) - 1]      # P2 = 300
q3 = rev_sorted[round(0.75 * n) - 1]      # P5 = 1800
iqr = q3 - q1
lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
mask_out = (sales["Revenue"] < lower) | (sales["Revenue"] > upper)
outlier_rows = sales[mask_out]
clean = sales[~mask_out]

hasil["soal1"] = {
    "data": sales.to_dict("records"),
    "mean_sebelum": float(sales["Revenue"].mean()),
    "mean_sesudah": float(clean["Revenue"].mean()),
    "q1": int(q1), "q3": int(q3), "iqr": int(iqr),
    "lower": float(lower), "upper": float(upper),
    "outlier_ids": outlier_rows["ID"].tolist(),
    "outlier_data": outlier_rows.to_dict("records"),
    "clean_data": clean.to_dict("records"),
    "selisih_mean": float(sales["Revenue"].mean() - clean["Revenue"].mean()),
    "penurunan_persen": float((sales["Revenue"].mean() - clean["Revenue"].mean()) / sales["Revenue"].mean() * 100),
}

# ---------- SOAL 2: Linear Correlation ----------
emp = pd.read_csv(f"{BASE}/Employee_Performance.csv")
features = ["Age", "Experience", "Training_Hours", "Projects"]
korelasi = {}
for f in features:
    r, p = stats.pearsonr(emp[f], emp["Performance"])
    korelasi[f] = {"r": float(r), "p": float(p), "abs_r": float(abs(r))}
urutan = sorted(korelasi.items(), key=lambda x: -x[1]["abs_r"])
hasil["soal2"] = {
    "data": emp.to_dict("records"),
    "korelasi": korelasi,
    "paling_kuat": urutan[0][0],
    "fitur_kuat": [k for k, v in urutan if v["abs_r"] > 0.7],
    "urutan": [k for k, v in urutan],
}

# ---------- SOAL 3: K-Means ----------
cust = pd.read_csv(f"{BASE}/Customer_Segmentation.csv")
X = cust[["Age", "Income", "Spending_Score"]].values
km = KMeans(n_clusters=3, random_state=42, n_init=10)
cust["Cluster"] = km.fit_predict(X)
profil = []
for c in sorted(cust["Cluster"].unique()):
    a = cust[cust["Cluster"] == c]
    profil.append({
        "klaster": int(c), "jumlah": int(len(a)), "ids": a["ID"].tolist(),
        "rata_age": float(a["Age"].mean()), "rata_income": float(a["Income"].mean()),
        "rata_spending": float(a["Spending_Score"].mean()),
        "centroid": [float(v) for v in km.cluster_centers_[c]],
    })
hasil["soal3"] = {
    "data": cust.to_dict("records"), "profil": profil,
    "inertia": float(km.inertia_),
}

# ---------- SOAL 4: Regresi Linear (split seed=0) ----------
house = pd.read_csv(f"{BASE}/House_Price.csv")
Xh = house[["Size_m2", "Rooms", "Distance_to_City"]].values
yh = house["Price"].values
Xtr, Xte, ytr, yte = train_test_split(Xh, yh, test_size=0.30, random_state=0)
model = LinearRegression().fit(Xtr, ytr)
pred_te = model.predict(Xte)
test_ids = [int(house.iloc[np.where((Xh == row).all(axis=1))[0][0]]["ID"]) for row in Xte]
model_full = LinearRegression().fit(Xh, yh)
pred_all = model_full.predict(Xh)
hasil["soal4"] = {
    "data": house.to_dict("records"),
    "koefisien": [float(v) for v in model.coef_], "intercept": float(model.intercept_),
    "koefisien_full": [float(v) for v in model_full.coef_], "intercept_full": float(model_full.intercept_),
    "r2_test": float(r2_score(yte, pred_te)),
    "rmse_test": float(np.sqrt(mean_squared_error(yte, pred_te))),
    "r2_all": float(r2_score(yh, pred_all)),
    "rmse_all": float(np.sqrt(mean_squared_error(yh, pred_all))),
    "n_train": int(len(ytr)), "n_test": int(len(yte)), "test_ids": test_ids,
    "prediksi_test": [{"id": tid, "aktual": float(a), "prediksi": float(p)}
                      for tid, a, p in zip(test_ids, yte, pred_te)],
    "rumus_split": f"Price = {model.intercept_:.2f} " + " ".join(
        f"{('+' if c >= 0 else '-')} {abs(c):.2f}*{f}"
        for c, f in zip(model.coef_, ["Size_m2", "Rooms", "Distance_to_City"])),
    "rumus_full": f"Price = {model_full.intercept_:.2f} " + " ".join(
        f"{('+' if c >= 0 else '-')} {abs(c):.2f}*{f}"
        for c, f in zip(model_full.coef_, ["Size_m2", "Rooms", "Distance_to_City"])),
}

# ---------- SOAL 5: What-If ----------
prod = pd.read_csv(f"{BASE}/Production.csv")
prod["Profit"] = prod["Revenue"] - prod["Cost"]
prod["Cost_baru"] = prod["Cost"] * 1.10
prod["Profit_baru"] = prod["Revenue"] - prod["Cost_baru"]
total_rev = float(prod["Revenue"].sum())
total_profit = float(prod["Profit"].sum())
total_profit_baru = float(prod["Profit_baru"].sum())
hasil["soal5"] = {
    "data": prod.to_dict("records"),
    "total_revenue": total_rev, "total_cost": float(prod["Cost"].sum()),
    "total_profit": total_profit, "total_cost_baru": float(prod["Cost_baru"].sum()),
    "total_profit_baru": total_profit_baru,
    "penurunan_profit": total_profit - total_profit_baru,
    "penurunan_persen": (total_profit - total_profit_baru) / total_profit * 100,
    "margin_lama": total_profit / total_rev * 100,
    "margin_baru": total_profit_baru / total_rev * 100,
    "kenaikan_cost": float(prod["Cost_baru"].sum() - prod["Cost"].sum()),
}

with open(r"C:\Users\41123\Documents\KNIME_Workspace\laporan\hasil_hitung.json", "w", encoding="utf-8") as f:
    json.dump(hasil, f, indent=2, ensure_ascii=False)

print("SOAL 1 : mean", hasil["soal1"]["mean_sebelum"], "->", hasil["soal1"]["mean_sesudah"],
      "| outlier", hasil["soal1"]["outlier_ids"])
print("SOAL 2 :", hasil["soal2"]["urutan"], "| kuat:", hasil["soal2"]["fitur_kuat"])
print("SOAL 3 :", [(p["klaster"], p["ids"]) for p in hasil["soal3"]["profil"]])
print("SOAL 4 : R2 test", round(hasil["soal4"]["r2_test"], 4), "RMSE", round(hasil["soal4"]["rmse_test"], 2),
      "| full R2", round(hasil["soal4"]["r2_all"], 4))
print("SOAL 5 : profit", total_profit, "->", total_profit_baru,
      "turun", round(hasil["soal5"]["penurunan_persen"], 1), "%")
print("\nJSON tersimpan.")
