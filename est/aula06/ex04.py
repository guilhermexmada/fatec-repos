import pandas as pd

tempos = [110, 115, 120, 112, 118, 121, 117, 113, 119, 300]

series = pd.Series(tempos)

media = series.mean()

mediana = series.median()

amp = series.max() - series.min()

var = series.var(ddof=0)

desv = series.std(ddof=0)

print('=== Diagnóstico de API (tempos de resposta em milissegundos) ===')
print(f'Média: {media}')
print(f'Mediana: {mediana}')
print(f'Amplitude: {amp}')
print(f'Variância populacional: {var}')
print(f'Desvio padrão populacional: {desv}')

# podemos identificar a presença de um outlier a partir da alta amplitude encontrada (190)
# o desvio padrão de aproximadamente 55 ms, quando comparado com a média de 134.5 ms, indica
# uma variação significativa no conjunto, provavelmente devida ao outlier (300)