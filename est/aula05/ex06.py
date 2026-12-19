import pandas as pd
import matplotlib.pyplot as plt

grupo_a = [10, 10, 10, 10, 10]
grupo_b = [2, 6, 10, 14, 18]

series_a = pd.Series(grupo_a)
series_b = pd.Series(grupo_b)

n = 0

for grupo in [series_a, series_b]:
    print(f'=== Analisando grupo {n} ===')
    media = grupo.mean()
    mediana = grupo.median()
    print(f'Média aritmética: {media}')
    print(f'Mediana: {mediana}')
    n = n + 1

# as medidas de tendência central utilizadas (média aritmética e mediana) não são suficientes para afirmar que ambos os grupos
# possuem o mesmo comportamente, pois eles são estruturalmente diferentes e isso pode ser percebido usando outra medida de tendência central
# conhecida como moda -> A é composto apenas por valores 10, enquanto não existe valor que se repete em B