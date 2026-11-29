import pandas as pd

pca = [4, 4.1, 4.0, 4.2, 4.1]
pcb = [2, 5, 3, 6, 4]

series_a = pd.Series(pca)
series_b = pd.Series(pcb)

media_a = series_a.mean()
media_b = series_b.mean()

desv_a = series_a.std(ddof=0)
desv_b = series_b.std(ddof=0)

print('=== Cenário de Uso de RAM (GB) ===')
print('=== Computador A ===')
print(f'Média: {media_a}')
print(f'Desvio Padrão Populacional: {desv_a}')
print('=== Computador B ===')
print(f'Média: {media_b}')
print(f'Desvio Padrão Populacional: {desv_b}')

# estatisticamente, o computador A apresenta um comportamnto mais estável e previsível que o computador B
# a alta variação no computador B pode indicar que existam diferentes momentos de pico de processamento