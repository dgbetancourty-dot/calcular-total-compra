# 1. Declarar el método (función)
def calcular_area(base, altura):
    
    # 3. Realizar cálculo
    area = base * altura
    
    # 4. Retornar resultado
    return area


# Programa principal
# Valores de ejemplo
base = 5
altura = 4

# 5. Llamar al método
resultado = calcular_area(base, altura)

# Mostrar resultado en consola
print("El área del rectángulo es:", resultado)