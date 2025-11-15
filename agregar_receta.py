import sqlite3

conn = sqlite3.connect("recetario.db")
cursor = conn.cursor()

cursor.execute("""
INSERT INTO recetas (titulo, descripcion, imagen)
VALUES 
('Pizza casera', 'Masa, salsa de tomate, queso y orégano', 'pizza.jpg'),
('Fideos con salsa', 'Fideos tirabuzón con salsa casera', 'fideos.jpg'),
('Ensalada fresca', 'Lechuga, tomate, zanahoria y aderezo', 'ensalada.jpg')
""")

conn.commit()
conn.close()

print("Recetas agregadas correctamente")
