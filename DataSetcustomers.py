import pandas as pd

# Ruta del archivo Excel
ruta_excel = r"C:\Users\josse\Desktop\Global_Superstore2\Global_Superstore2_cleaned.xlsx"

# Cargar datos
df = pd.read_excel(ruta_excel)

# Seleccionar y renombrar columnas para esquema híbrido
df_hibrido = df[[
    'order_id', 'order_date', 'ship_date', 'ship_mode', 'order_priority', 'year',
    'shipping_cost', 'profit', 'discount', 'quantity', 'sales',
    'customer_id', 'customer_name', 'segment', 'city', 'state', 'country', 'postal_code', 'market', 'region',
    'product_id', 'category', 'sub-category', 'product_name'
]].copy()

# Renombrar sub-category para evitar guion
df_hibrido.rename(columns={'sub-category': 'sub_category'}, inplace=True)

# Crear columnas embebidas para cliente y producto como diccionarios (opcional para MongoDB)
df_hibrido['customer'] = df_hibrido.apply(lambda row: {
    'customer_id': row['customer_id'],
    'customer_name': row['customer_name'],
    'segment': row['segment'],
    'city': row['city'],
    'state': row['state'],
    'country': row['country'],
    'postal_code': row['postal_code'],
    'market': row['market'],
    'region': row['region']
}, axis=1)

df_hibrido['product'] = df_hibrido.apply(lambda row: {
    'product_id': row['product_id'],
    'category': row['category'],
    'sub_category': row['sub_category'],
    'product_name': row['product_name']
}, axis=1)

# Eliminar columnas originales embebidas para evitar duplicados
df_hibrido.drop(columns=[
    'customer_id', 'customer_name', 'segment', 'city', 'state', 'country', 'postal_code', 'market', 'region',
    'product_id', 'category', 'sub_category', 'product_name'
], inplace=True)

# Guardar a CSV listo para importar a MongoDB
ruta_csv = r"C:\Users\josse\Desktop\Global_Superstore2\Global_Superstore2_hybrid_schema.csv"
df_hibrido.to_csv(ruta_csv, index=False)

print(f"Archivo CSV guardado en: {ruta_csv}")