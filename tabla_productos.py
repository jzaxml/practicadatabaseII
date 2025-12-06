import pandas as pd

ruta = r"C:\Users\josse\Desktop\Global_Superstore2\Global_Superstore2_cleaned.xlsx"
df = pd.read_excel(ruta)
df.columns = df.columns.str.strip()

# Extraer productos únicos
products = df[['product_id', 'product_name', 'category', 'sub-category']].drop_duplicates()

# Guardar en CSV
products.to_csv("products.csv", index=False, encoding="utf-8")
print("Archivo products.csv generado")