from analisis import (
    calcular_media,
    calcular_maxima,
    calcular_minima,
    contar_mayores,
    resumen_temperaturas,
    tendencia,
    media_calidos
)

temperaturas = [18.5, 21.2, 19.8, 23.1, 25.4]

print("=== INFORME DE TEMPERATURAS ===")
print("Número de registros:", len(temperaturas))
print("Máxima:", calcular_maxima(temperaturas))
print("Mínima:", calcular_minima(temperaturas))
print("Media :", round(calcular_media(temperaturas), 2))
print("Días por encima de 20 grados:", contar_mayores(temperaturas, 20))
print(resumen_temperaturas(temperaturas))

for i in range(1, len(temperaturas)):
    diferencia = temperaturas[i] - temperaturas[i-1]
    resultado = tendencia(temperaturas[i - 1], temperaturas[i])
    print(f"Día {i} → Día {i+1}: {resultado} ({round(diferencia, 2)} ºC)")

media_cal = media_calidos(temperaturas, 100)
if media_cal is None:
    print("No se registraron dias cálidos")
else:
    print("Media de los dias cálidos:", round(media_cal, 2))