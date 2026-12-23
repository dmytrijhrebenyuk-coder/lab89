import pandas as pd
import matplotlib.pyplot as plt

FILE = "comptage_velo_2018.csv"
df = pd.read_csv(FILE, sep=None, engine="python", encoding="utf-8-sig")
df = df.dropna(axis=1, how="all")
print(df.head())
df.info()
print(df.describe())

date_col = next(c for c in df.columns if c.lower().startswith("date"))
text = df[date_col].astype(str)
df[date_col] = pd.to_datetime(text, dayfirst="/" in text.iloc[0])
df = df[df[date_col].dt.year == 2018]

paths = df.select_dtypes("number").columns.tolist()
print("\nЗагальна кількість велосипедистів за 2018 рік:", int(df[paths].sum().sum()))

monthly = df.groupby(df[date_col].dt.month)[paths].sum()
chosen = monthly.sum().sort_values(ascending=False).index[:3]
for name in chosen:
    print(f"{name}: найпопулярніший місяць {monthly[name].idxmax()} ({int(monthly[name].max())})")

path = chosen[0]
print(f"\nДинаміка за місяцями, {path}:")
print(monthly[path])
print("Зміна до попереднього місяця, %:")
print(monthly[path].pct_change().mul(100).round(1))

monthly[path].plot(marker="o", figsize=(9, 5), title=f"{path}, 2018")
plt.xlabel("Місяць")
plt.ylabel("Кількість велосипедистів")
plt.xticks(range(1, 13))
plt.grid(True)
plt.tight_layout()
plt.savefig("cyclists_2018.png", dpi=150)
plt.show()
