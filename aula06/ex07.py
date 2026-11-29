import pandas as pd

tempos = [100, 105, 110, 102, 108, 115, 120, 103, 107, 500]

series = pd.Series(tempos)

media = series.mean()
mediana = series.median()
amplitude = series.max() - series.min()
desvio_padrao = series.std(ddof=0)

print('=== Tempos de Resposta do Servidor - Análise de Dispersão ')
print(f'Média: {media}')
print(f'Mediana: {mediana}')
print(f'Amplitude: {amplitude}')
print(f'Desvio padrão populacional: {desvio_padrao}')

alerta = 0
outliers = []

for t in tempos:
    if t > (media + desvio_padrao):
        alerta = 1
        outliers.append(t)

if alerta == 1:
    print('=== ALERTA DE REDE ===')
    print(f'Possíveis outliers detectados entre os tempos de resposta do servidor: {outliers}')

# tendo em vista a presença de outliers (500) levando em consideração a alta amplitude (400)
# e a alta diferença entre média e mediana (40.5) assim como o elevado desvio padrão (117),
# podemos dizer que a mediana é mais fiel na representação do comportamento do conjunto de dados,
# uma vez que busca a tendência central sem levar em consideração o valor dos dados, incluindo o outlier