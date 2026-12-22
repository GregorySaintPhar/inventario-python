import psycopg

with psycopg.connect(
    host="127.0.0.1",
    port=5432,
    dbname="inventario",
    user="postgres",
) as conexion:
    productos = conexion.execute(
        "SELECT nombre, precio, stock FROM productos ORDER BY id"
    ).fetchall()

for nombre, precio, stock in productos:
    print(f"{nombre} | ${precio:,.2f} | Stock: {stock}")