quant_requisicoes = 5000

timeout = 150

prob_erro = 150 / 5000

prob_sucesso = 1 - prob_erro

print(f'Probabilidade de requisição com erro de timeout: {(prob_erro * 100):.2f}%')
print(f'Probabilidade de requisição bem-sucedida: {(prob_sucesso * 100):.2f}%')