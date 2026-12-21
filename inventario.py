class Product:
    def __init__(self, name, price, stock, category):
        self.name = name
        self.category = category
        self._price = 0
        self._stock = 0
        self.price = price
        self.stock = stock

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value < 0:
            print(f"Error: precio inválido ({value}). Sin cambio.")
            return
        self._price = value

    @property
    def stock(self):
        return self._stock

    @stock.setter
    def stock(self, value):
        if value < 0:
            print(f"Error: stock inválido ({value}). Sin cambio.")
            return
        self._stock = value

    def add_stock(self, quantity):
        if quantity <= 0:
            print("Error: cantidad inválida.")
            return
        self.stock += quantity
        print(f"  '{self.name}': stock actualizado a {self.stock} unidades.")

    def reduce_stock(self, quantity):
        if quantity <= 0:
            print("Error: cantidad inválida.")
            return
        if quantity > self.stock:
            print(
                f"  Error: stock insuficiente en '{self.name}'. "
                f"Disponible: {self.stock}"
            )
            return
        self.stock -= quantity

    def total_value(self):
        return self._price * self._stock

    def __str__(self):
        return (
            f"{self.name} | ${self._price:,.2f} | "
            f"Stock: {self._stock} | {self.category}"
        )

    def __repr__(self):
        return f"Product('{self.name}', {self._price}, {self._stock})"


class DigitalProduct(Product):
    def __init__(self, name, price, size_mb, category="Digital"):
        super().__init__(name, price, 999999, category)
        self.size_mb = size_mb

    def reduce_stock(self, quantity):
        print(f"  Descarga de '{self.name}' registrada. Siempre disponible.")

    def __str__(self):
        return (
            f"{self.name} | ${self._price:,.2f} | "
            f"{self.size_mb} MB | {self.category} [DIGITAL]"
        )


class Inventory:
    def __init__(self):
        self._products = []

    def add_product(self, product):
        if not isinstance(product, Product):
            print("Error: solo instancias de Product o subclases.")
            return
        self._products.append(product)
        print(f"  '{product.name}' agregado al inventario.")

    def search_by_name(self, name):
        name_lower = name.lower()
        for product in self._products:
            if product.name.lower() == name_lower:
                return product
        return None

    def list_all(self):
        if not self._products:
            print("El inventario está vacío.")
            return

        print(f"\n{'=' * 60}")
        print(f"  INVENTARIO ({len(self._products)} productos)")
        print(f"{'=' * 60}")

        for i, product in enumerate(self._products, 1):
            print(f"  {i:2}. {product}")

        print(f"{'=' * 60}\n")

    def total_inventory_value(self):
        total = 0
        for product in self._products:
            if not isinstance(product, DigitalProduct):
                total += product.total_value()
        return total

    def low_stock_products(self, minimum=10):
        return [
            p for p in self._products
            if not isinstance(p, DigitalProduct) and p.stock < minimum
        ]

    def __len__(self):
        return len(self._products)

    def __str__(self):
        return f"Inventario con {len(self._products)} productos"


print("=" * 60)
print("  SISTEMA DE INVENTARIO - Inicializando...")
print("=" * 60)

# 1. Crear el inventario
inventory = Inventory()
print(f"\n{inventory}")

# 2. Agregar 5 productos físicos
print("\n--- Agregando productos físicos ---")

inventory.add_product(
    Product("Laptop Dell XPS 13", 15000, 5, "Electrónica")
)
inventory.add_product(
    Product("Mouse Logitech MX", 850, 20, "Periféricos")
)
inventory.add_product(
    Product("Teclado Mecánico", 2200, 3, "Periféricos")
)
inventory.add_product(
    Product('Monitor 24" 4K', 4500, 8, "Electrónica")
)
inventory.add_product(
    Product("Webcam HD 1080p", 650, 6, "Accesorios")
)

# 3. Agregar 2 productos digitales
print("\n--- Agregando productos digitales ---")

inventory.add_product(
    DigitalProduct("Curso Python Avanzado", 299, 150, "Cursos")
)
inventory.add_product(
    DigitalProduct("Suite Adobe Creative", 999, 4096, "Software")
)

# 4. Listar todos los productos
inventory.list_all()

# 5. Buscar un producto
print("--- Búsqueda de productos ---")

name_to_search = "Mouse Logitech MX"
product_found = inventory.search_by_name(name_to_search)

if product_found:
    print(f"  Encontrado: {product_found}")
    print(
        f"  Valor en inventario: "
        f"${product_found.total_value():,.2f}"
    )
else:
    print(
        f"  '{name_to_search}' no encontrado en el inventario."
    )

print()

# Búsqueda fallida
name_to_search2 = "Impresora Laser"
result2 = inventory.search_by_name(name_to_search2)

if result2:
    print(f"  Encontrado: {result2}")
else:
    print(
        f"  '{name_to_search2}' no está en el inventario.\n"
    )

# 6. Simular ventas
print("--- Procesando ventas ---")

inventory.search_by_name("Laptop Dell XPS 13").reduce_stock(2)
inventory.search_by_name("Teclado Mecánico").reduce_stock(2)
inventory.search_by_name("Curso Python Avanzado").reduce_stock(10)
inventory.search_by_name("Webcam HD 1080p").reduce_stock(5)

print()

# 7. Valor total del inventario
value = inventory.total_inventory_value()

print(
    f"--- Valor total del inventario (físicos): "
    f"${value:,.2f} ---\n"
)

# 8. Productos con stock bajo
print("--- Productos con stock bajo (menos de 10 unidades) ---")

low_stock = inventory.low_stock_products(minimum=10)

if low_stock:
    for p in low_stock:
        print(
            f"  ALERTA: {p.name} - solo {p.stock} unidades"
        )
else:
    print("  Todos los productos tienen stock suficiente.")

print()

# 9. Estado final del inventario
inventory.list_all()