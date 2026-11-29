respostas = [200, 400, 500]

a = []
b = []

for res in respostas:
    if res == 200:
        a.append(res)
    if res == 400 or res == 500:
        b.append(res)

prob_a = len(a) / len(respostas)
prob_b = len(b) / len(respostas)
prob_c = 1 - prob_b

print(f'Probabilidade de obter status 200: {prob_a:.2f}')
print(f'Probabilidade de obter erro (400 ou 500): {prob_b:.2f}')
print(f'Probabilidade de obter sucesso (pela regra do complemento): {prob_c:.2f}')