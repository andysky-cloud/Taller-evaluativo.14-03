import pandas as pd

df = pd.DataFrame({
    "codigo": ["P01","P02","P03","P04","P05"],
    "nombre": ["Teclado","Mouse","Monitor","Audifonos","camara"],
    "precio": [50000,30000,800000,120000,150000],
    "cantidad": [10,15,5,8,6]
})

df.to_csv("inventario.csv", index=False)

df = pd.read_csv("inventario.csv")

print("productos")
print(df)

total = (df["precio"] * df["cantidad"]).sum()
print("total inventario:", total)