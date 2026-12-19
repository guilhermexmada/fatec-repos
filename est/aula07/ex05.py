import numpy as np
import pandas as pd

# simulando 10000 lançamentos de dado
testes = np.random.randint(1, 7, size=10000)

series = pd.Series(testes)

freq_absoluta = series.value_counts()

freq_relativa = freq_absoluta / len(testes)

dif_teorica = freq_relativa - 0.1667

print(f'=== Frequência Relativa dos Lançamentos para cada Face === \n{freq_relativa}')
print(f'=== Difereça entre cada Frequência com Probabilidade Teórica de 16.67% === \n{dif_teorica}')

