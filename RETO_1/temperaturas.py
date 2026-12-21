from analisis import (
    calcular_media,
    calcular_maxima,
    calcular_minima,
    contar_mayores,
    resumen_temperaturas,
    tendencia,
    media_calidos,
    extraer_temperaturas,
    filtrar_por_ciudad
)
from datos import temperaturas

#Extraemos la colimna de temperaturas 
valores = extraer_temperaturas(temperaturas)
resultado = filtrar_por_ciudad
print("=== INFORME DE TEMPERATURAS ===")
print("Número de registros:", len(temperaturas))
print("Máxima:", calcular_maxima(valores))
print("Mínima:", calcular_minima(valores))
print("Media :", round(calcular_media(valores), 2))
print("Días por encima de 20 grados:", contar_mayores(valores, 20))
print(resumen_temperaturas(valores))

for i in range(1, len(valores)):
    diferencia = valores[i] - valores[i-1]
    resultado = tendencia(valores[i - 1], valores[i])
    print(f"Día {i} → Día {i+1}: {resultado} ({round(diferencia, 2)} ºC)")

media_cal = media_calidos(valores, 20)
if media_cal is None:
    print("No se registraron dias cálidos")
else:
    print("Media de los dias cálidos:", round(media_cal, 2))

print("\n=== REGISTROS DE ZARAGOZA ===")
for registro in filtrar_por_ciudad(temperaturas, "Zaragoza"):
    print(registro["dia"], registro["temperatura"])

print("\n=== EVOLUCIÓN DÍA A DÍA POR CIUDAD ===")
for ciudad in ["Zaragoza", "Huesca"]:
    registros_ciudad = filtrar_por_ciudad(temperaturas, ciudad)
    valores_ciudad = extraer_temperaturas(registros_ciudad)

    print(f"\n--- {ciudad} ---")
    for i in range(1, len(valores_ciudad)):
        diferencia = valores_ciudad[i] - valores_ciudad[i-1]
        resultado = tendencia(valores_ciudad[i-1], valores_ciudad[i])
        print(f"Día {i} → Día {i+1}: {resultado} ({round(diferencia, 2)} ºC)")