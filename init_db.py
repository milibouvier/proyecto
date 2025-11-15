import sqlite3

# Crear la base de datos nueva
conn = sqlite3.connect("recetario.db")
c = conn.cursor()

# Crear tabla recetas
c.execute('''
CREATE TABLE recetas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL,
    descripcion TEXT NOT NULL,
    imagen TEXT NOT NULL
)
''')

# Insertar recetas de ejemplo
recetas = [
    ("Empanadas", "Deliciosas empanadas de carne, clásicas de la cocina argentina.", "/static/imagenes/empanadas.jpg"),
    ("Milanesa", "Milanesa jugosa y dorada, acompañada de papas fritas.", "/static/imagenes/milanesa.jpg"),
    ("Pizza", "Pizza casera con mucho queso y tu topping favorito.", "/static/imagenes/pizza.jpg")
]

c.executemany("INSERT INTO recetas (titulo, descripcion, imagen) VALUES (?, ?, ?)", recetas)

# Guardar y cerrar
conn.commit()
conn.close()

print("Base de datos creada correctamente con recetas y sus imágenes.")






