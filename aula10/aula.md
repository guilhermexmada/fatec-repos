# Estatística - Aula 09

## Variáveis aleatórias

Como representar numericamente resultados e fenômenos aleatórios?

Uma **variável aleatória** é uma função matemática que associa um valor numérico a cada resultado possível de um experimento aleatório.

```
# exemplo: lançar 1 dado

resultados possíveis = {1,2,3,4,5,6}

V.A. X = número obtido

x ∈ {1, 2, 3, 4, 5, 6}

# exemplo: monitorar API

resultados possíveis = qualquer tempo t > 0 ms

V.A. X = tempo de resposta (ms)

x ∈ {0, +∞}
```

Uma variável aleatória não significa caos nem falta de regras, mas apenas que o valor exato antes da medição é incerto. A distribuição de probabilidades continua bem definida. Alguns exemplos:

- Número de erros
- Tempos de resposta
- Quantidade de clientes
- Número de acessos
- Taxa de cliques (CTR)
- Consumo de memória

### Variável Aleatória Discreta

V.A. cujos valores possíveis são um conjunto **finito e enumerável**. Resulta de contagem.

- Número de usuários: 1,2,3,4,...
- Número de erros: 0,1,2,...
- Requisições HTTP
- Mensagens em fila

### Variável Aleatória Contínua 

V.A. que pode assumir qualquer valor real dentro de um intervalo contínuo. Resulta de medições.

- Tempo de resposta de API: pode ser 120ms, 120.5ms, 120.537ms, ...
- Temperatura de processador (C°)
- Consumo de memória RAM (GB)
- Velocidade de download (Mbps)
- Latência de rede (ms)
- Tempo de execução de algoritmo (s)

### Distribuição de probabilidades

Tabela, fórmula ou gráfico que descreve como as probabilidades estão distribuídas entre todos os possíveis valores de uma V.A.

| Valor de X | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| P(X = x) | 1/6 | 1/6 | 1/6 | 1/6 | 1/6 | 1/6 |
| % | 16.67% | 16.67% | 16.67% | 16.67% | 16.67% | 16.67% |

**Regra Fundamental**: a soma de todas as probabilidades de todos os valores possíveis de uma V.A. Discreta deve ser exatamente 1.

1/6 + 1/6 + 1/6 + 1/6 + 1/6 + 1/6 = 6/6 = 1 (se a soma for diferente de 1, a distribuição não é válida)

### Distribuição uniforme discreta

Ocorre quando todos os k valores possíveis de uma V.A. Discreta têm exatamente a mesma probabilidade (`P(X=x) = 1/k`)

```
# exemplo clássico: lançar 1 dado
k = 6 resultados possíveis
P(X=x) = 1/6 ~0.1667 para x ∈ {1, 2, 3, 4, 5, 6}

# exemplo computação: load balancer
k = 4 servidores
probabilidade de cada servidor receber 1 requisição: P(S = i) = 1/4 = 25%
```

### Modelando a distribuição teórica

Criando os vetores de resultados e probabilidades teóricas de um dado usando `numpy`:

```
import numpy as np
# Valores possíveis do dado (1 a 6)
resultados = np.arange(1, 7)
# Probabilidade uniforme de 1/6 para cada face
probabilidades = np.ones(6) / 6
print("Resultados:", resultados)
print("Probabilidades:", probabilidades)
```

Simulando 1.000 realizações de uma V.A.

```
import numpy as np
# Configura semente para reproducibilidade
np.random.seed(42)
# Simula 1.000 lançamentos de um dado de 6 faces
lancamentos = np.random.randint(1, 7, size=1000)
# Exibe os primeiros 20 resultados
print("Primeiros 20 lançamentos:")
print(lancamentos[:20])
```

### Distribuição binomial

Modela o número de sucessos (k) em uma sequência (n) de ensaios de Bernoulli independentes, onde cada ensaio pode resultar em FRACASSO ou SUCESSO.

- N = número fixo de tentativas/ensaios
- 2 resultados possíveis = SUCESSO ou FRACASSO
- Probabilidade de sucesso (p) é constante para todos os resultados
- Ensaios são independentes, o resultado de um não afeta o outro

Exemplo prático:

Cenário de Testes de Usabilidade (CTR):
- Uma interface apresenta um novo botão para n = 10 usuários.
- A probabilidade histórica de um usuário clicar no botão é p = 0,3 (30%).
- Cada usuário decide clicar ou não de forma independente.
- Pergunta: Qual a probabilidade de EXATAMENTE k = 4 usuários clicarem?



```
- N = 10
- P = 0.3
- 1 - P = 0.7
- k = 4

P(X = k) = C(n, k) * p^k * (1 - p)^(n - k)

onde:
- n = número de tentativas
- k = número de sucessos
- p = probabilidade de sucesso
```

### Calcando a biomial em python

A biblioteca SciPy oferece a função binom.pmf() para calcular a probabilidade exata:

```
from scipy.stats import binom
# Parâmetros: k = 4 sucessos, n = 10 tentativas, p = 0.3 probabilidade
probabilidade = binom.pmf(k=4, n=10, p=0.3)
print(f"Probabilidade exata P(X = 4): {probabilidade:.4f}")
print(f"Em porcentagem: {probabilidade * 100:.2f}%")
```

**PMF (Probability Mass Function)**: função que atribui uma probabilidade pontual P(X=x) a cada valor específico de x de uma V.A. Discreta.

```
binom.pmf(k, n, p) calcula a probabilidade de um valor exato K 
# ex: P(X = 4) exatamente 4 cliques

binom.cdf(k, n, p) calcula a probabilidade acumulada P(X <= k)
# ex: P(X <= 4) no máximo 4 cliques
```

### Distribuições de Probabilidades Contínuas

Como uma V.A. Contínua pode assumir infinitos valores em um intervalo, a probabilidade de um valor pontual exato é matematicamente igual a zero. Por isso, trabalhamos com V.A. Contínua usando probabilidades em INTERVALOS P(a <= X <= b). Por exemplo, qual a probabilidade do tempo de resposta estar entre 100 ms e 120 ms? 

Para isso, usamos a **Função de Densidade de Probabilidade** (PDF)

É uma curva contínua onde a **área sob a curva** entre 2 pontos a e b representa a probabilidade P(a ≤ X ≤ b) - lembrando que a área total sob a curva é **rigorosamente** igual a 1.

- Variável discreta = PMF (pontual) -> altura das barras no gráfico de probabilidade P(X=x)
- Variável contínua = PDF (densidade) -> área sob a curva no gráfico de probabilidade P(a ≤ X ≤ b)