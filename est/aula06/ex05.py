import pandas as pd

cpu = [45, 48, 46, 47, 49, 50, 46, 47, 48, 95]

series = pd.Series(cpu)

media = series.mean()

mediana = series.median()

amplitude = series.max() - series.min()

desvio_padrao = series.std(ddof=0)

print('=== Cenário de Desempenho de Servidor ===')
print(f'Média: {media}')
print(f'Mediana: {mediana}')
print(f'Amplitude: {amplitude}')
print(f'Desvio padrão populacional: {desvio_padrao}')

# podemos detecar a presença de outliers olhando para a alta amplitude (50)
# o outlier 95% teve influência na obteção de uma média aritmética maior que a mediana