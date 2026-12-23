import pandas as pd

df = pd.read_csv("life_expectancy_extended.csv")
print(df)
print(df.head(3))
print(df.dtypes)
print("Рядків і стовпців:", df.shape)
print(df.describe())

# Попереднє оброблення
df["Year"] = df["Year"].astype(int)
df["Population"] = df["Population"].astype(int)
df["GDP_per_capita"] = (df["GDP"] / df["Population"]).round(2)

print("\nРоки з тривалістю життя понад 73 роки:")
print(df[df["Life_expectancy"] > 73][["Country Name", "Year", "Life_expectancy"]])

result = df.sort_values("Life_expectancy", ascending=False)
print("\nСортування за тривалістю життя:")
print(result[["Country Name", "Year", "Life_expectancy", "GDP_per_capita"]])

# Групування
grouped = df.groupby("Country Name")["Life_expectancy"].agg(["mean", "max", "min"]).round(3)
print("\nТривалість життя за країнами:")
print(grouped)
print("Кількість унікальних країн:", df["Country Name"].nunique())

result.to_csv("analysis_result.csv", index=False)
grouped.to_csv("grouped_result.csv")
