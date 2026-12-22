-- Tabla de productos del inventario
CREATE TABLE productos (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nombre TEXT NOT NULL,
    precio NUMERIC(10, 2) NOT NULL CHECK (precio >= 0),
    stock INTEGER NOT NULL CHECK (stock >= 0),
    categoria TEXT NOT NULL
);

-- Productos iniciales
INSERT INTO productos (nombre, precio, stock, categoria) VALUES
    ('Laptop Dell XPS 13', 15000, 5, 'Electrónica'),
    ('Mouse Logitech MX', 850, 20, 'Periféricos'),
    ('Teclado Mecánico', 2200, 3, 'Periféricos'),
    ('Monitor 24" 4K', 4500, 8, 'Electrónica'),
    ('Webcam HD 1080p', 650, 6, 'Accesorios');