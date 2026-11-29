import pandas as pd

dados = [10, 12, 15, 18, 20]
series = pd.Series(dados)

media = series.mean()
mediana = series.median()

valor_max = series.max()
valor_min = series.min()
amplitude = valor_max - valor_min

variancia_pop = series.var(ddof=0)

desvio_pop = series.std(ddof=0)

print(f'Conjunto de dados: {dados}')
print(f'Média: {media}')
print(f'Mediana: {mediana}')
print(f'Amplitude: {amplitude}')
print(f'Variância populacional: {variancia_pop}')
print(f'Desvio padrão populacional: {desvio_pop}')