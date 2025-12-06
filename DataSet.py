import pandas as pd

# 1. Cargar el archivo Excel
df = pd.read_excel(r"C:\Users\josse\Desktop\Global_Superstore2\Global_Superstore2.xlsx")

# 2. Información general del dataset
print("=== Información general ===")
print(df.info())
print("\nPrimeras filas:")
print(df.head())

# 3. Limpieza básica
print("\n=== Limpieza básica ===")
# Eliminar duplicados
df = df.drop_duplicates()

# Normalizar nombres de columnas
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# Revisar valores nulos
print("\nValores nulos por columna:")
print(df.isnull().sum())

df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')
print(df['order_date'].head())
print(df['order_date'].dtype)
df['order_date'] = df['order_date'].dt.strftime('%Y-%m-%d')

df['ship_date'] = pd.to_datetime(df['ship_date'], errors='coerce')
print(df['ship_date'].head())
print(df['ship_date'].dtype)
df['ship_date'] = df['ship_date'].dt.strftime('%Y-%m-%d')
"""
✅ Checklist de homogeneización
- ✔ Convertir todas las fechas con pd.to_datetime.
- ✔ Manejar errores con errors='coerce'.
- ✔ Elegir un formato estándar (YYYY-MM-DD es el más usado).
- ✔ Extraer año, mes, día si necesitas análisis por periodos.
"""

# Ejemplo: rellenar nulos en 'sales' con 0 si existe esa columna
if 'sales' in df.columns:
    df['sales'] = df['sales'].fillna(0)

# 4. Exploración inicial
print("\n=== Exploración inicial ===")
print("Dimensiones del dataset:", df.shape)
print("\nEstadísticas descriptivas:")
print(df.describe(include='all'))

# Distribución de categorías (ejemplo: país)
if 'country' in df.columns:
    print("\nTop países por cantidad de registros:")
    print(df['country'].value_counts().head(10))

# 5. Ejemplos de análisis exploratorio
print("\n=== Ejemplos de análisis ===")

# Ventas promedio por país
if 'country' in df.columns and 'sales' in df.columns:
    print("\nVentas promedio por país:")
    print(df.groupby('country')['sales'].mean().sort_values(ascending=False).head(10))

# Top 5 productos más vendidos
if 'product' in df.columns and 'sales' in df.columns:
    print("\nTop 5 productos más vendidos:")
    print(df.groupby('product')['sales'].sum().sort_values(ascending=False).head(5))

# Ventas por año (si existe columna 'order_date')
if 'order_date' in df.columns:
    df['year'] = pd.to_datetime(df['order_date']).dt.year
    print("\nVentas por año:")
    print(df.groupby('year')['sales'].sum())
# 6. Guardar el dataset limpio (opcional)

# Crear dataset de productos únicos
products = df[['product_id', 'product_name', 'category', 'sub-category', 'sales', 'quantity']].drop_duplicates()

# Renombrar columnas para que coincidan con el esquema
products = products.rename(columns={
    'product_name': 'name',
    'sales': 'price',
    'quantity': 'stock'
})

products_path = r"C:\Users\josse\Desktop\Global_Superstore2\products.xlsx"
products.to_excel(products_path, index=False)
print(f"\nDataset de productos guardado en: {products_path}")

# Guardar el DataFrame en un archivo CSV
products.to_csv(r"C:\Users\josse\Desktop\Global_Superstore2\products.csv", index=False)

cleaned_path = r"C:\Users\josse\Desktop\Global_Superstore2\Global_Superstore2_cleaned.xlsx"
df.to_excel(cleaned_path, index=False)
print(f"\nDataset limpio guardado en: {cleaned_path}")


df.to_csv(r"C:\Users\josse\Desktop\Global_Superstore2\Global_Superstore2.csv", index=False)
# -*- coding: utf-8 -*-

"""Created on Thu Jun 22 10:00:00 2024
✅ Qué hace este script
- Carga el archivo Excel en un DataFrame.
- Muestra información general (info, head).
- Limpia duplicados, normaliza nombres de columnas y revisa nulos.
- Explora dimensiones y estadísticas básicas.
- Ejecuta análisis rápidos: ventas por país, productos más vendidos, ventas por año.
"""