import pandas as pd

servidor_a = [100, 102, 98, 101, 99]
servidor_b = [70, 130, 90, 110, 100]

series_a = pd.Series(servidor_a)
series_b = pd.Series(servidor_b)

media_a = series_a.mean()
media_b = series_b.mean()

amp_a = series_a.max() - series_a.min()
amp_b = series_b.max() - series_b.min()

desv_pop_a = series_a.std(ddof=0)
desv_pop_b = series_b.std(ddof=0)

print('=== Servidor A ===')
print(f'Média: {media_a}')
print(f'Amplitude: {amp_a}')
print(f'Desvio padrão populacional: {desv_pop_a}')
print('=== Servidor B ===')
print(f'Média: {media_b}')
print(f'Amplitude: {amp_b}')
print(f'Desvio padrão populacional: {desv_pop_b}')

# O servidor A apresenta maior estabilidade que o servidor B, tendo em vista
# uma amplitude de 4 contra 60 (não apresenta outliers) e um desvio padrão
# de 1.4 contra 20 (tempos de resposta bem consistentes, ou seja, sempre próximos da média)
# Isso significa, em última instância, maior previsibilidade e melhor experiência para o usuário