def  calcular_volumen(alto, largo, ancho):
     # El cálculo con los valores verdaderos como con los medidos
     # se realizará con el mísmo método
    volumen= abs(alto * largo * ancho)
    return volumen

def calcular_error_volumen(valor_verdadero, valor_medido):
    # Error absoluto
    error_absoluto = abs(valor_verdadero - valor_medido)
    
    # Evitar división por cero
    if valor_verdadero == 0:
        print("No se puede calcular el error relativo (valor verdadero = 0)")
        return
    
    # Error relativo
    error_relativo = error_absoluto / abs(valor_verdadero)
    
    # Error relativo porcentual
    error_porcentual = error_relativo * 100
    
    # Mostrar resultados
    print(f"Volumen real: {valor_verdadero}")
    print(f"Volumen medido: {valor_medido}")
    print(f"Error absoluto: {error_absoluto}")
    print(f"Error relativo: {error_relativo}")
    print(f"Error relativo porcentual: {error_porcentual}%")

def calcular_error_lados(valor_real, error_cometido, lado_medido):

    # Evito división por 0
    if valor_real == 0:
        print("no se puede calcular el error relativo (valor real = 0))")
        return
    
    # Obtengo valor medio
    valor_medido = valor_real + error_cometido
    
    # Obtengo error absoluto
    error_absoluto = abs(valor_real - valor_medido)

    # Obtengo error relativo
    error_relativo = error_absoluto / abs(valor_real)

    # Muestro resultados
    print(f"Errores para la medición del lado: {lado_medido}")
    print(f"Valor real: {valor_real}")
    print(f"Valor medido: {valor_medido}")
    print(f"Error relativo: {error_relativo}")

calcular_error_lados(4.5, 0.05, "a")
calcular_error_lados(8.5, 0.09, "b")
calcular_error_lados(3.5, 0.03, "c")

volumen_verdadero = calcular_volumen(4.5, 8.5, 3.5)
volumen_medido = calcular_volumen(4.55, 8.59, 3.53)
calcular_error_volumen(volumen_verdadero, volumen_medido)