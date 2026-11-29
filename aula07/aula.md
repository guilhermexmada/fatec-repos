# Estatística - Aula 07

## Fundamentos de Probabilidade

A probabilidade é uma ferramenta matemática para modelar o **futuro** e quantificar a **incerteza** antes que eventos aconteçam.

Alguns exemplos de eventos de software incertos:

- Qual a probabilidade de uma requisição HTTP falhar?
- Qual a probabilidade de um servidor ficar indisponível?
- Qual a probabilidade de um usuário clicar em um botão?

### Processos Aleatórios x Processos Determinísticos

Para responder essas perguntas, a probabilidade estuda **experimentos aleatórios**. Um experimento aleatório é um evento cujo resultado não pode ser determinado antecipadamente com certeza, mesmo conhecendo as condições nas quais ele ocorre.

Exemplos de experimentos aleatórios:

- Lançar uma dado
- Lançar uma moeda
- Selecionar um usuário
- Receber uma requisição

Usando o exemplo da moeda: conhecemos os 2 resultados possíveis - CARA ou COROA - mas não podemos prever com 100% de certeza o resultado antes de lançar a moeda. Se repetirmos o lançamento 1000 vezes, a sequência de CARAS e COROAS parecerá desordenada, mas apesar da incerteza individual de cada lançamento, existe uma **regularidade estatística** no longo prazo (50% cara, 50% coroa)

Experimentos aleatórios também podem ser chamados de **processos aleatórios ou estocásticos**.

Processos aleatórios geram resultados variáveis que não podem ser previstos com exatidão. Já processos determinísticos são perfeitamente previsíveis a partir de condições iniciais.

### Espaço Amostral (Ω)

Conjunto de todos os resultados possíveis num experimento aleatório.

São propriedades do espaço amostral:

- **Completude**: contém absolutamento todos os resultados possíveis
- **Mutuamente exclusivo**: ocorrerá exatamente 01 dos resultados em cada realização do experimento
- **Cardinalidade**: o número total de elementos do espaço amostral é denotado por `n(Ω)`

```
# exemplo: lançar moeda
Ω = {cara, coroa}
n(Ω) = 2

# exemplo: lançar dado
Ω = {1, 2, 3, 4, 5, 6}
n(Ω) = 6

# exemplo: código de respostas http de um microserviço qualquer
Ω = {200, 400, 500}
n(Ω) = 3
```
### Eventos

Subconjuntos do espaço amostral Ω que representam o objeto de interesse. Dizemos que um evento **ocorreu** se o resultado do experimento pertence ao subconjunto selecionado.

```
# exemplo: lançar um dado
Ω = {1, 2, 3, 4, 5, 6}

evento A = 'obter número par'

A = {2, 4, 6} 
n(A) = 3
```

| Evento Certo | Evento Impossível | Evento Possível |
| --- | --- | --- |
| SEMPRE acontecerá | NUNCA acontecerá | Pode ou não acontecer |
| Ex: obter número menor que 7 | Ex: obter número 8 | Ex: obter número maior que 4 | 
| A = Ω | A = { } | A = {5, 6} |
| P(A) = 1 (100%) | P(A) = 0 (0%) | 0 < P(A) < 1 |

### Cálculo da Probabilidade (P)

P(A) = (num. resultados favoráveis a A) / (num. total de resultados possíveis em Ω)

```
P(A) = n(A) / n(Ω)
```

**Equiprobabilidade**: premissa importante para a fórmula acima - só é válida se todos os elementos do espaço amostral possuem exatamente a mesma chance de ocorrer (dado não viciado, moeda perfeita, consulta 100% aleatória)

### Evento complementar (A^c)

Cálculo da probabilidade de um **evento oposto** acontecer.

O complemento de um evento A é o evento A **não ocorrer**.

```
P(A^c) = 1 - P(A)
```

Frequentemente, é muito mais fácil calcular a probabilidade de um evento falhar, do que todas as combinações complexas de sucesso.

Sabendo P(falha), obtemos P(sucesso) com `1 - P(falha)`.

### Probabilidade na computação

Considere o monitoramento de um sistema que avaliou 1000 requisições (`n(Ω) = 1000`). Analisando os logs, constatou-se que 20 requisições apresentaram falha (`n(erro) = 20`)

```
P(erro) = 20 / 1000 ou 0,02 ou 2%
```

Considere um servidor com uma probabilidade de ficar indisponível igual a 2% (`P(indisponibilidade) = 0.02`). Calculando a probabilidade do evento complementar, sabemos que ele tem 98% de probabilidade de permanecer disponível.

```
P(disponibilidade) = 1 - P(indisponibilidade)

P(disponibilidade) = 1 - 0.02 = 0.98 = 98%
```

### Implementação em Python

Cálculo direto da probabilidade.

```
# Cálculo da probabilidade de obter número par no dado
favoraveis = 3
possiveis = 6
probabilidade = favoraveis / possiveis
print(f"Probabilidade decimal: {probabilidade}")

# Convertendo para porcentagem
porcentagem = probabilidade * 100
print(f"Probabilidade percentual: {porcentagem}%")

# Resultado no console:
# Probabilidade decimal: 0.5
# Probabilidade percentual: 50.0
```

Simulando lançamentos de dado com NumPy

```
# --- simulacao_dado.py ---

import numpy as np

# Simulando um único lançamento de dado (de 1 a 6)
resultado_unico = np.random.randint(1, 7)
print(f"Resultado do lançamento: {resultado_unico}")

# Simulando 1.000 lançamentos de uma só vez
lancamentos_1000 = np.random.randint(1, 7, size=1000)

print(f"Primeiros 10 lançamentos: {lancamentos_1000[:10]}")
print(f"Total de lançamentos realizados: {len(lancamentos_1000)}")
```

Estimando probabilidade de lançamentos de dado por simulação

```
# --- estimativa_experimental.py ---

import numpy as np

# Simulando 10.000 lançamentos de um dado
resultados = np.random.randint(1, 7, size=10000)

# Contando quantas vezes obteve o número 6
quantidade_seis = np.sum(resultados == 6)

# Calculando a probabilidade experimental
prob_experimental = quantidade_seis / len(resultados)
print(f"Frequência de 6s obtida: {quantidade_seis}")
print(f"Probabilidade Experimental: {prob_experimental:.4f}")
print(f"Probabilidade Teórica (1/6): {1/6:.4f}")
```

A **Probabilidade Teórica** é aquela calculada matematicamente antes do experimento real, envolvendo valores exatos e imutáveis.

A **Probabilidade Experimental** é aquela obtida observando a frequência relativa em experimentos repetidos, envolvendo a **Lei dos Grandes Números** (quanto maior a amostra, mais a probabilidade experimental converge para a probabilidade teórica)

Alguns exemplos de aplicações práticas da probabilidade na computação:

- **Análise de falhas**: prever taxas de erro em APIs e sistemas ditribuídos
- **Segurança e fraudes**: identificar probabilidade de invasões e anomalias
- **SLA e disponibilidade**: garantir *uptime* em ambiente *cloud*
- **Testes A/B**: avaliar preferências de usuários entre versões do mesmo software
- **Teoria das Filas**: dimensionar servidores e o tempo de espera dos processos
- **Inteligência Artificial**: escrever algoritmos de *machine learning* (Classificação Naive Bayes)