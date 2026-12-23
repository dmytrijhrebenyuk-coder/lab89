import pandas as pd

df = pd.read_csv("life_expectancy_usa_ukr.csv")
df = df.drop(columns="Indicator Name").rename(columns={"Value": "Life_expectancy"})
keys = ["Country Code", "Year"]
gdp = pd.read_csv("gdp.csv").rename(columns={"Value": "GDP"})
pop = pd.read_csv("population.csv").rename(columns={"Value": "Population"})
df = df.merge(pop[keys + ["Population"]], on=keys, how="left")
df = df.merge(gdp[keys + ["GDP"]], on=keys, how="left")
df.to_csv("life_expectancy_extended.csv", index=False)
