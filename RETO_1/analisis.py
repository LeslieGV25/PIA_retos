# --- Funciones de análisis ---
def calcular_media(lista):
    return sum(lista) / len(lista)

def calcular_maxima(lista):
    return max(lista)

def calcular_minima(lista):
    return min(lista)

def contar_mayores(lista, umbral):
    contador = 0
    for t in lista:
        if t > umbral:
            contador = contador + 1
    return contador

#funciones dentro de otras funciones
def clasificar_temperatura(t):
    if t < 20:
        return "frío"
    elif t <= 25:
        return "templado"
    else:
        return "calor"

def resumen_temperaturas(lista):
    resumen = []
    for t in lista:
        etiqueta = clasificar_temperatura(t)
        resumen.append((t, etiqueta))
    return resumen

def tendencia(a, b):
    # calculo la diferencia entre el día siguiente (b) y el anterior (a)
    diferencia = b - a
    if diferencia > 0:
        # si la diferencia es mayor que 0 → devuelvo "sube"
        return "sube"
    # si la diferencia es menor que 0 → devuelvo "baja"
    elif diferencia < 0:
        return "baja"
    # si no es ninguna de las dos (es 0) → devuelvo "igual"
    else:
        return "igual"

#media de los dias cálidos
def media_calidos(lista, umbral):
    # preparo un contador de días que superan el umbral, empezando en 0
    contador = 0
    suma_calidos = 0
    # recorro la lista
    for t in lista:
        # si la temperatura supera el umbral:
        if t > umbral:
            # sumo 1 al contador    
            contador += 1
            # añado la temperatura a la suma
            suma_calidos +=  t
    # al terminar el bucle: si el contador sigue en 0 → devuelvo None
    if contador == 0:
         return None
    # si no → devuelvo la suma dividida entre el contador
    else:
        return suma_calidos / contador

def extraer_temperaturas(registros):
    # preparo una lista vacía para guardar los números
    valores = []
    # recorro los registros (cada uno es un diccionario)
    for registro in registros:
        # saco el valor de la clave "temperatura" del registro y lo añado a la lista
        valores.append(registro["temperatura"])
    # al terminar el bucle, devuelvo la lista
    return valores

def filtrar_por_ciudad(registros, ciudad):
    resultado = []
    for registro in registros:
        if registro["ciudad"] == ciudad:
            resultado.append(registro)
    return resultado
