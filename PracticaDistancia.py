import os
import math

# Limpiar pantalla
os.system("cls" if os.name == "nt" else "clear")

# Pedir datos
x1 = float(input("Dame x1: "))
y1 = float(input("Dame y1: "))
x2 = float(input("Dame x2: "))
y2 = float(input("Dame y2: "))

# Calcular distancia
distancia = math.sqrt((x2 - x1)*2 + (y2 - y1)*2)

# Mostrar resultado
print(f"\nLa distancia entre p1({x1},{y1}) y p2({x2},{y2}) es igual a: {distancia:.0f}")