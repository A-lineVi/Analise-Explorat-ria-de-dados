import pandas as pd
import numpy as np

num_leituras = 1389
data_inicial = '2025-11-01 08:00:00'
temp_alvo = 75.5
desvio_padrao = 0.25

datas = pd.date_range(start= data_inicial, periods= num_leituras, freq= '63.078min')

temperaturas = temp_alvo + np.random.normal(0, desvio_padrao, num_leituras)
temperaturas = np.round(temperaturas, 2)

df = pd.DataFrame({
    'Data_Hora': datas,
    'Temperatura_C': temperaturas
})

df.to_csv('leituras_pasteurizacao.csv', index=False, sep=';', decimal=',')
print("Arquivo das leituras de temperatura criado com sucesso!")
print()
idx_min = df['Temperatura_C'].idxmin()
idx_max = df['Temperatura_C'].idxmax()

registro_min = df.loc[idx_min]
registro_max = df.loc[idx_max]

print('-' * 15)
print(" Resultado da Analise de Temperatura.\nNo periodo de dois meses")
print('-' * 15)
print(f"~ Menor Temperatura Registrada ~\n{registro_min['Temperatura_C']:.2f}°C em {registro_min['Data_Hora']}")
print()
print(f"~ Maior Temperatura Registrada ~\n{registro_max['Temperatura_C']:.2f}°C em {registro_max['Data_Hora']}")