import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

df = pd.DataFrame({
    "ID": range(1, 51),
    "Idade": np.random.randint(18, 66, 50),
    "Tempo_Uso": np.random.randint(1, 101, 50),
    "Nota": np.random.randint(0, 11, 50)
})

print(df)

idade = df['Idade']
tempo_uso = df['Tempo_Uso']
nota = df['Nota']

for coluna in [idade, tempo_uso, nota]:
    media = coluna.mean()
    mediana = coluna.median()
    moda = coluna.mode()
    print(f'=== Analisando coluna ===')
    print(f'Média aritmética: {media}')
    print(f'Mediana: {mediana}')
    print(f'Moda: {moda}')

plt.hist(idade)
plt.xlabel("Idades")
plt.ylabel("Frequências")
plt.title("Distribuição das Idades")
plt.show()

plt.hist(nota)
plt.xlabel("Notas")
plt.ylabel("Frequências")
plt.title("Distribuição das Notas")
plt.show()

plt.boxplot(tempo_uso)
plt.ylabel("Tempos de uso (ms)")
plt.title("Distribuição dos Tempos de Uso")
plt.show()