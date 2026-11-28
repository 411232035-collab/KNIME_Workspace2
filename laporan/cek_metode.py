"""Memeriksa metode kuartil dan stabilitas split 70/30."""
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_squared_error

BASE = r"C:\Users\41123\Documents\KNIME_Workspace\data"
sales = pd.read_csv(f"{BASE}/Sales_Data.csv")
rev = sorted(sales["Revenue"].values)
n = len(rev)
print("Revenue terurut:", rev, "n =", n)

# Metode "rounded rank" (1-based, dibulatkan) - umum di tutorial dasar
q1_rank = rev[round(0.25 * n) - 1]
q3_rank = rev[round(0.75 * n) - 1]
iqr = q3_rank - q1_rank
lo, hi = q1_rank - 1.5 * iqr, q3_rank + 1.5 * iqr
print(f"\nRounded-rank: Q1=P{round(0.25*n)}={q1_rank}, Q3=P{round(0.75*n)}={q3_rank}, IQR={iqr}")
print(f"Batas: [{lo}, {hi}] -> outlier: {[x for x in rev if x < lo or x > hi]}")
print("Mean sebelum:", np.mean(rev))
clean = [x for x in rev if lo <= x <= hi]
print("Mean sesudah:", np.mean(clean), "data bersih:", clean)

print("\n=== Stabilitas split 70/30 (House Price) ===")
house = pd.read_csv(f"{BASE}/House_Price.csv")
X, y = house[["Size_m2", "Rooms", "Distance_to_City"]].values, house["Price"].values
for seed in [0, 1, 2, 3, 7, 10, 42, 123]:
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.30, random_state=seed)
    m = LinearRegression().fit(Xtr, ytr)
    p = m.predict(Xte)
    print(f"seed={seed:3d}: test_IDs={[house.iloc[np.where((X==r).all(axis=1))[0][0]]['ID'] for r in Xte]} "
          f"R2={r2_score(yte,p):7.4f} RMSE={np.sqrt(mean_squared_error(yte,p)):7.3f} "
          f"koef={np.round(m.coef_,1)} intercept={m.intercept_:.1f}")
