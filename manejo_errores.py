
# 3. Excepciones personalizadas

class EdadInvalidaError(Exception):
    """Excepción personalizada para edades no válidas (menores a 0)."""
    pass

def validar_edad(edad):
    if edad < 0:
        raise EdadInvalidaError("¡Error! La edad no puede ser un número negativo.")
    print(f"Edad validada con éxito: {edad} años.")



# Función Principal para ejecutar la actividad
# 1 y 2. Captura básica y Múltiples excepciones
def main():
  
    print("--- 1 y 2. División de Números ---")
    try:
        # Pedimos los datos al usuario
        numerador = float(input("Ingresa el primer número (dividendo): "))
        denominador = float(input("Ingresa el segundo número (divisor): "))
        
        # Intentamos realizar la división
        resultado = numerador / denominador
        print(f"El resultado de la división es: {resultado}\n")

    except ZeroDivisionError:
        print("Error: No es posible dividir entre cero (0).\n")
        
    except ValueError:
        print("Error: Por favor, ingresa solo números válidos (no letras ni caracteres especiales).\n")


    # 3. Probando la Excepción Personalizada
  
    print("--- 3. Validación de Edad ---")
    try:
        user_edad = int(input("Ingresa tu edad: "))
        validar_edad(user_edad)
    except EdadInvalidaError as e:
        print(e)
    except ValueError:
        print("Error: La edad debe ser un número entero.")
    print()  # Salto de línea


   
    # 4. Limpieza de recursos (finally)
    print("--- 4. Simulación de Gestión de Recursos ---")
    try:
        print("Abriendo archivo...")
        # Forzamos un error dentro del bloque para demostrar que finally siempre corre
        print("Procesando datos del archivo...")
        error_simulado = 10 / 0  
        
    except ZeroDivisionError:
        print("-> Se capturó un error durante la lectura del archivo.")
        
    finally:
        # Este bloque se ejecuta SÍ O SÍ, haya error o no
        print("Cerrando archivo...")


if __name__ == "__main__":
    main()