def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "Error: división por cero"
    return a / b

if __name__ == "__main__":
    print("Calculadora simple")
    print("Suma 2 + 3 =", sumar(2, 3))
    print("Resta 5 - 2 =", restar(5, 2))
    print("Multiplicación 4 * 3 =", multiplicar(4, 3))
    print("División 10 / 2 =", dividir(10, 2))

def potencia(a, b):
    return a ** b
print("Potencia 2 ^ 3 =", potencia(2, 3))

# Proyecto de prueba: Calculadora simple en Python
# Modificación de prueba para subir a GitHub

