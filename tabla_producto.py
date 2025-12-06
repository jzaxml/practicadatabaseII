import pandas as pd

# Ruta del archivo Excel
ruta = r"C:\Users\josse\Desktop\Global_Superstore2\Global_Superstore2_cleaned.xlsx"
df = pd.read_excel(ruta)
df.columns = df.columns.str.strip()

# Extraer clientes únicos
customers = df[['customer_id', 'customer_name', 'segment', 'city', 'state',
                'country', 'postal_code', 'region', 'market']].drop_duplicates()

# Guardar en CSV
customers.to_csv("customers.csv", index=False, encoding="utf-8")
print("Archivo customers.csv generado")