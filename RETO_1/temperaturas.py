temperaturas = [18.5, 21.2, 19.8, 23.1, 25.4]
#temperaturas = [30.1, 31.5, 29.8, 32.0, 33.4, 28.5]

print("=== INFORME DE TEMPERATURAS ===")
print("Número de registros:", len(temperaturas))

maxima = max(temperaturas)
minima = min(temperaturas)
media = sum(temperaturas) / len(temperaturas)

print("máxima:", maxima)
print("mínima:", minima)
print("media:", round(media, 2))

# Cuantos dias pasan de 20?
dias_calidos = 0
suma_calidos = 0
for t in temperaturas:
    if t > 20:
        dias_calidos += 1
        suma_calidos += t
print("Dias por encima de 20 grados:", dias_calidos)

if dias_calidos > 0:
    media_calidos = suma_calidos / dias_calidos
    print("Media de los dias calidos:", round(media_calidos, 2))
else:
    print("No hay dias calidos.")


# aviso si hay calor extremo
if maxima > 30:
    print("ALERTA: temperatura extrema detectada")
else:
    print("Sin alertas de calor extremo.")


print("\n=== EVOLUCIÓN DÍA A DÍA ===")

dias_suben = 0
for i in range(1, len(temperaturas)):
    diferencia = temperaturas[i] - temperaturas[i - 1]

    if diferencia > 0:
        tendencia = "🔺 sube"
        dias_suben += 1
    elif diferencia < 0:
        tendencia = "🔻 baja"
    else:
        tendencia = "➖ igual"

    print(f"Día {i} → Día {i+1}: {tendencia} ({round(diferencia, 2)} ºC)")
print("Las veces que sube la temperatura:", dias_suben)


print("\n=== ETIQUETAS ===")
etiquetas = []
for t in temperaturas:
    if t < 20:
        etiqueta = "frío"
    elif t <= 25:
        etiqueta = "templado"
    else:
        etiqueta = "calor"

    etiquetas.append((str(t),etiqueta))


print(etiquetas)