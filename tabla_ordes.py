import pandas as pd
import json
from bson import json_util

ruta = r"C:\Users\josse\Desktop\Global_Superstore2\Global_Superstore2_cleaned.xlsx"
df = pd.read_excel(ruta)
df.columns = df.columns.str.strip()

# Convertir columnas a datetime
df['order_date'] = pd.to_datetime(df['order_date']).dt.strftime("%Y-%m-%d")
df['ship_date'] = pd.to_datetime(df['ship_date']).dt.strftime("%Y-%m-%d")

# Agrupar por order_id y construir documentos
orders = []
for order_id, group in df.groupby("order_id"):
    order = {
        "order_id": order_id,
        "order_date": group["order_date"].iloc[0],
        "ship_date": group["ship_date"].iloc[0],
        "ship_mode": group["ship_mode"].iloc[0],
        "customer_id": group["customer_id"].iloc[0],
        "order_priority": group["order_priority"].iloc[0],
        "year": int(group["year"].iloc[0]),
        "shipping_cost": float(group["shipping_cost"].iloc[0]),
        "order_items": []
    }
    for _, row in group.iterrows():
        order["order_items"].append({
            "product_id": row["product_id"],
            "product_name": row["product_name"],
            "category": row["category"],
            "sub_category": row["sub-category"],
            "sales": float(row["sales"]),
            "quantity": int(row["quantity"]),
            "discount": float(row["discount"]),
            "profit": float(row["profit"])
        })
    orders.append(order)

# Exportar con fechas como BSON Date
with open("orders.json", "w", encoding="utf-8") as f:
    f.write(json_util.dumps(orders, indent=2))

print("Archivo orders.json generado con fechas en formato ISODate")