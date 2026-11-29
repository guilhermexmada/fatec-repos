# Estatística - Aula 08

## Operações com probabilidade e eventos

- Experimento Aleatório: Fenômenos 
estocásticos com incerteza.
- Espaço Amostral (Ω): Conjunto de todos 
os resultados possíveis.
- Eventos: Subconjuntos do espaço amostral 
(A ⊆ Ω).
- Probabilidade Clássica: P(A) = n(A) / n(Ω).
- Eventos Certo (P=1) e Impossível (P=0).
- Evento Complementar: P(Aᶜ) = 1 - P(A).

Em aplicações reais de tecnologia, raramente analisamos eventos isolados. Precisamos saber as chances de dois sistemas falharem juntos, a probabilidade de um usuário ser da categoria A ou B, ou como falhas independentes se multiplicam em um cluster.

### União de eventos (A ∪ B)

Representa a ocorrência do evento A OU do evento B.

```
# exemplo: lançar dado
Ω = {1, 2, 3, 4, 5, 6}
A (obter 2) = {2}
B (obter 5) = {5}
A ∪ B (obter 2 ou 5) = {2, 5}

# fórmula da união
P(A ∪ B) = P(A) + P(B) - P(A ∩ B)

P(A) = 1/6
P(B) = 1/6
P(A ∪ B) = 1/6 + 1/6 = 2/6 = 1/3
```

Se apenas somarmos as probabilidades de A e B, elementos que se repetem entre A e B serão contados 2 vezes. Por isso, subtraímos a intersecção entre os eventos.

### Intersecção de eventos (A ∩ B)

Representa a ocorrência simultânea do evento A E do evento B.

```
# exemplo
P(A) = 0.5
P(B) = 0.4
P(A ∩ B) = 0.2
P(A ∪ B) = 0.5 + 0.4 - 0.2 = 0.7 ou 70%
```

### Eventos mutuamente exclusivos

Representa a impossibilidade de ocorrer um evento A E um evento B (`A ∩ B = ∅`)

```
se A ∩ B = ∅, P(A ∩ B) = 0

# exemplo: obter 2 e 5 no mesmo lançamento de dado
```

Nesse caso, a fórmula de união fica mais simples: `P(A ∪ B) = P(A) + P(B)` (não subtrai a intersecção, pois ela não existe)

```
P(A) (obter 2) = 1/6
P(B) (obter 5)= 1/6
P(A ∪ B) = 1/6 + 1/6 = 2/6 = 1/3 ou ~33%
```

### Eventos independentes

Quando a ocorrência de 1 evento não afeta a probabilidade do outro.

```
# fórmula
P(B | A) = P(B)

# exemplo : lançar 1 moeda 2 vezes seguidas
```

**Regra da multiplicação**: para eventos independentes, a probabilidade conjunta é o produto:

``` 
P(A ∩ B) = P(A) × P(B)

# exemplo : lançar moeda
# qual a probabilidade de obter cara no 1° lançamento e cara no 2°?

P(cara no 1°) = 1/2
P(cara no 2°) = 1/2
P(cara ∩ cara) = 1/2 * 1/2 = 1/4 ou 25%
```

### Aplicações em computação

Considere um levantamento de dados de 1000 usuários num sistema:

- 600 usam Android
- 500 usam iPhone
- 300 usam ambos

Qual a probabilidade de selecionar alguém que usa Android OU iPhone?

```
P(Android) = 600/1000 = 0.6
P(iPhone) = 500/1000 = 0.5
P(Android ∩ iPhone) = 300/1000 = 0.3

P(Android ∪ iPhone) = 0.6 + 0.5 - 0.3 = 0.8 ou 80%
# resposta : 80% dos usuários usam pelo menos 1 dos sistemas operacionais
```

Simulando 10.000 lançamentos de moeda com `numpy`:

```
# Simulação de 10.000 lançamentos de moeda com escolha aleatória
resultados = np.random.choice(["Cara", "Coroa"], size=10000)
# Visualizando os primeiros 20 resultados
print("Primeiros 20 lançamentos:", resultados[:20])
# Calculando a probabilidade experimental de obter Cara
caras = np.sum(resultados == "Cara")
probabilidade_exp = caras / len(resultados)
print(f"Total de Caras: {caras}")
print(f"Probabilidade Experimental: {probabilidade_exp:.4f} ({probabilidade_exp*100:.2f}%)")
# Frequência observada aproxima-se dos 50% teóricos conforme N cresce.
```

Simulando 100.000 lançamentos de dado com `numpy`: 

```
# Gerando 100.000 lançamentos para cada dado de forma independente
dado1 = np.random.randint(1, 7, 100000)
dado2 = np.random.randint(1, 7, 100000)
# Verificando onde AMBOS os dados resultaram em 6
resultado_duplo_6 = (dado1 == 6) & (dado2 == 6)
# Probabilidade experimental (proporção de True)
prob_exp = resultado_duplo_6.mean()
prob_teorica = 1 / 36
print(f"Probabilidade Experimental: {prob_exp:.4f} ({prob_exp*100:.2f}%)")
print(f"Probabilidade Teórica (1/36): {prob_teorica:.4f} ({prob_teorica*100:.2f}%)")
```