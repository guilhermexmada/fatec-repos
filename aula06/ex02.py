import pandas as pd

grupo_a = [100, 100, 100, 100, 100]
grupo_b = [80, 90, 100, 110, 120]

n = 0

print(f'=== Análise de conjuntos de dados ===')

for grupo in [grupo_a, grupo_b]:
    series = pd.Series(grupo)
    media = series.mean()
    mediana = series.median()
    amplitude = series.max() - series.min()
    variancia_amostral = series.var()
    variancia_populacional = series.var(ddof=0)
    desvio_amostral = series.std()
    desvio_populacional = series.std(ddof=0)
    print(f'=== Análise n°{n} ===')
    print(f'Conjunto = {grupo}')
    print(f'Média aritmética = {media}')
    print(f'Mediana = {mediana}')
    print(f'Valor máximo = {series.max()}')
    print(f'Valor mínimo = {series.min()}')
    print(f'Amplitude = {amplitude}')
    print(f'Variância amostral = {variancia_amostral}')
    print(f'Variância populacional = {variancia_populacional}')
    print(f'Desvio padrão amostral = {desvio_amostral}')
    print(f'Desvio padrão populacional = {desvio_populacional}')
    n = n + 1

# o grupo B apresenta maior dispersão de dados porque todas as 
# métricas de dispersão são maiores que as do grupo A, que por 
# sinal são todas nulas. Isso ocorre porque o grupo A é composto
# por valores iguais (100), enquanto o grupo B é composto por
# diferentes valores, produzindo as mesmas média e mediana, mas 
# altas amplitude (o maior valor é distante do menor valor) e 
# desvios padrão (grande distância de cada valor até a média)