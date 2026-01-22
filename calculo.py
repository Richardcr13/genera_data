import pandas as pd
import numpy as np

# Simulamos tu dataset de 1M de filas y 100 columnas
df = pd.DataFrame(np.random.randint(0, 6, size=(1000000, 100)))

# Calculamos memoria inicial
memoria_inicial = df.memory_usage(deep=True).sum() / (1024**2) # En MB

# Añadimos las 3 columnas optimizadas
for i in range(6):
    df[f'flag_nulo_{i}'] = np.random.randint(0, 2, size=1000000).astype('int8')

# Calculamos memoria final
memoria_final = df.memory_usage(deep=True).sum() / (1024**2) # En MB
print(memoria_final)
impacto = ((memoria_final - memoria_inicial) / memoria_inicial) * 100
print(f"Impacto real en memoria: {impacto:.2f}%")