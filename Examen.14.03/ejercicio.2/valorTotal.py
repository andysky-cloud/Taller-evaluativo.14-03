import pandas as pd

df = pd.read_csv("inventario.csv")

print("producto mas costoso")
print(df.loc[df["precio"].idxmax()])

print("")

print("producto con mas cantidad")
print(df.loc[df["cantidad"].idxmax()])

df["valor_total"] = df["precio"] * df["cantidad"]

print("")
print("tabla actualizada")
print(df)

df.to_csv("inventario.csv", index=False)

print("")
print("archivo actualizado")