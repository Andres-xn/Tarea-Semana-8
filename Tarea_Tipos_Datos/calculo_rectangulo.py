# Programa: cálculo del área y perímetro de un rectángulo
# Descripción: Este programa solicita al usuario la base y altura de un rectángulo,
#              calcula su área y perímetro, y muestra los resultados en pantalla.
# Autor: Andres Andachi
# Fecha: [09/01/2026]

# Solicitar datos al usuario
base = float(input("Ingrese la base del rectángulo (en cm): "))
altura = float(input("Ingrese la altura del rectángulo (en cm): "))

# Cálculos
area = base * altura
perimetro = 2 * (base + altura)

# Tipos de datos utilizados
nombre_figura = "Rectángulo"      # string
es_mayor_que_cuadrado = bool(base != altura)  # boolean
numero_de_lados = 4               # integer

# Mostrar resultados
print("\n--- Resultados ---")
print(f"Figura: {nombre_figura}")
print(f"Base: {base} cm")
print(f"Altura: {altura} cm")
print(f"Área: {area} cm²")
print(f"Perímetro: {perimetro} cm")
print(f"¿Es un cuadrado?: {not es_mayor_que_cuadrado}")
print(f"Número de lados: {numero_de_lados}")
