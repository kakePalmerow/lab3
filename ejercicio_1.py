temperaturas = [18, 25, 31, 12, 28, 35, 20]
num_temperatura = 0
contador_frio = 0
contador_templado = 0
contador_calor = 0

for temp in temperaturas:
    num_temperatura += 1
    if temp < 15:
        print(f"la temperatura {num_temperatura} fue fria")
        contador_frio += 1
    elif temp > 25:
            print(f"la temperatura {num_temperatura} fue calurosa")
            contador_calor += 1
    else:
            print(f"la temperatura {num_temperatura} fue templada")
            contador_templado += 1

print(f"------------------------------------------")
print(f"Hubo {contador_frio} temperaturas frias")
print(f"Hubo {contador_templado} temperaturas templadas")
print(f"Hubo {contador_calor} temperaturas calientes")