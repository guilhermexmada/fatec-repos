import numpy as np
import pandas as pd

num_requisicoes = 10_000
estados = ["Sucesso", "Erro"]
probabilidades = [0.95, 0.05]

# simulando 10000 requisições de API
resultados = np.random.choice(estados, size=num_requisicoes, p=probabilidades)

total_erros = np.sum(resultados == "Erro")
porcentagem_erros = (total_erros / num_requisicoes) * 100

print(f"Total de requisições: {num_requisicoes}")
print(f"Total de erros: {total_erros}")
print(f"Porcentagem de erros: {porcentagem_erros:.2f}%")

