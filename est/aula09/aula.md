# Estatística - Aula 09

## Probabilidade Condicional e Teorema de Bayes

O que acontece com a probabilidade de um evento quando **recebemos uma nova informação**?

Imagine um app mobile com 10.000 usuários ativos, no qual 6.000 usam Android e 4.000 usam iPhone. A priori, a probabilidade de um usuário Android é de 60%. Mas e se alguém nos disser que ele é um desenvolvedor Python?

Essa nova informação muda completamente a análise, pois exclui do universo analisado todos os usuários que não usam Python. A nova pergunta seria: *qual a probabilidade de um usuário Android, sabendo que ele usa Python?* - isso se chama **probabilidade condicional**.

### Probabilidade Condicional

P(A | B) = Probabilidade de A, dado B *(probabilidade de A ocorrer, sabendo que B ocorreu)*

Nesses casos, o espaço amostral Ω é reduzido ao subconjunto B. Calculamos a probabilidade de A considerando SOMENTE os elementos de A que também estão em B. A probabilidade de B deve ser maior que zero.

```
# exemplo: tabela de frequência
        | Python | Java | Total |
Android |  300   | 300  |  600  |
iOS     |  100   | 300  |  400  |
Total   |  400   | 400  |  1000 |

total de usuários na amostra = 1000
usuários de python = 400 (300 Android + 100 iOS)
usuários de android que usam python = 300 (intersecção entre android e pyhton)

P(Android | Python) = 300 / 400 = 0.75 ou 75%

# fórmula geral
P(A | B) = P(A ∩ B) / P(B), sendo P(B) > 0
```

**CUIDADO**: A ordem faz toda a diferença! Não confunda P(A | B) e P(B | A)! Ambos os casos usam o mesmo numerador, mas os denominadores são diferentes.

```
# exemplo : probabilidade de um usuário python, sabendo que ele usa android

P(A ∩ B) (usuários android e python) = 300 

P(A) (usuários android) = 600

P(B | A) = 300 / 600 = 0.5 ou 50%
```

### Eventos independentes

Dois eventos A e B são independentes quando a ocorrência de B não altera a probabilidade de A.

```
# condição de independência
P(A | B) = P(A)

se P(A|B) ≠ P(A), os 2 eventos são DEPENDENTES
```

**Regra de multiplicação geral**: `P(A ∩ B) = P(B) × P(A | B)`
**Regra da multiplicação para eventos independentes**: `P(A ∩ B) = P(A) × P(B)` (lançar 1 moeda ou 1 dado)

### Teorema de Bayes

Imagine um sistema de monitoramento de segurança (IDS) que detecta possíveis ataques em um servidor Web. Se ele disparar um alerta, qual a **probabilidade REAL do servidor estar sofrendo um ataque**?

A ideia do teorema de Bayes é inverter a causa: 

- A evidência observada (efeito) foi o disparo do alarme
- A causa oculta (hipótese) é o ataque real acontecendo

Geralmente conhecemos a taxa de acerto do alarme quando existe um ataque -> P(Alerta | Ataque)

Mas, na prática, precisamos saber o inverso: a probabilidade de um ataque quando um alerta dispara -> P(Ataque | Alerta)

O teorema de Bayes atualiza a estimativa inicial de probabilidade quando aparece uma nova evidência.

```
# fórmula
P(A | B) = [ P(B | A) × P(A) ] / P(B)

P(A) : estimativa inicial
P(B | A) : a chance de observar B quando A aconteceu
P(B) : chance de B em todos os cenários possíveis
P(A | B) : probabilidade atualizada após levar em conta B
```

Sistemas modernos de e-mail (como Gmail ou Outlook) usam algoritmos bayesianos para filtrar 
mensagens indesejadas antes que cheguem à caixa de entrada.
O servidor analisa a presença de certas palavras-chave (ex: 'promoção', 'grátis', 'prêmio', 'desconto') no 
texto da mensagem.
Vamos calcular exatamente a probabilidade de uma mensagem ser spam quando 
encontramos uma dessas palavras específicas!

Considere os dados:

- 10% de todos os e-mails recebidos são SPAM: P(Spam) = 0,10
- 90% das mensagens são E-MAILS NORMAIS: P(Normal) = 0,90
- 80% dos e-mails de Spam contêm a palavra suspeita: P(Palavra | Spam) = 0,80
- 5% dos e-mails Normais contêm essa mesma palavra: P(Palavra | Normal) = 0,05

Um novo e-mail chega ao servidor contendo a palavra suspeita. Qual a probabilidade dele ser SPAM? (`P(Spam | Palavra) = ?`)

A palavra suspeita pode aparecer em 2 situações: em um e-mail SPAM ou em um e-mail NORMAL.

- P(Palavra ∩ Spam) = P(Palavra | Spam) * P(Spam) = 0.8 * 0.1 = 0.08 ou 8%
- P(Palavra ∩ Normal) = P(Palavra | Normal) * P(Normal) = 0.05 * 0.9 = 0.045 ou 4.5%
- A probabilidade total da palavra suspeita aparecer é 0.08 + 0.045 = 0.125 ou 12.5%

Agora vamos aplicar Bayes: 

- P(Spam | Palavra) = P(Palavra ∩ Spam) / P(Palavra)
- P(Spam | Palavra) = 0.08 / 0.125 = 0.64 ou 64%

Interpretando: antes da evidência, a probabilidade de ocorrer um e-mail de SPAM era de 10%. Após encontrarmos a palavra suspeita (`P(Spam | Palavra)`) a probabilidade desse e-mail ser SPAM saltou para 64%.

### Implementação em Python

Implementando o teorema de Bayes em python:

```
p_spam = 0.10
p_palavra_spam = 0.80
p_palavra_normal = 0.05
p_normal = 1 - p_spam
# Probabilidade Total da Evidência P(Palavra)
p_palavra = (p_palavra_spam * p_spam) + (p_palavra_normal * p_normal)
# Aplicação do Teorema de Bayes
p_spam_dado_palavra = (p_palavra_spam * p_spam) / p_palavra
print("Resultado em Decimal:", p_spam_dado_palavra)
```

Formatando saídas de porcentagem:

```
# Formatando o resultado em porcentagem conforme a fonte
p_porcentagem = p_spam_dado_palavra * 100
print(f"Probabilidade de ser Spam: {p_porcentagem:.1f}%")
# Saída: Probabilidade de ser Spam: 64.0%
# Exibição resumida completa
print("-" * 40)
print(f"P(Spam) A Priori : {p_spam*100:.1f}%")
print(f"P(Palavra Total) : {p_palavra*100:.1f}%")
print(f"P(Spam | Palavra) : {p_porcentagem:.1f}%")
print("-" * 40)
```

Criando uma função bayesiana reutilizável:

```
# Função genérica para calcular P(A|B) via Teorema de Bayes
def calcular_bayes(p_b_dado_a, p_a, p_b):
 """
 Calcula a probabilidade a posteriori P(A|B).
 p_b_dado_a: Verossimilhança P(B|A)
 p_a: Probabilidade a priori P(A)
 p_b: Probabilidade total da evidência P(B)
 """
 return (p_b_dado_a * p_a) / p_b
# Executando para o filtro de spam:
resultado = calcular_bayes(p_palavra_spam, p_spam, p_palavra)
print("Resultado via Função:", resultado) # Saída: 0.6
```

### Aplicações em computação

- Filtros de Spam e Antispam para e-mails
- Classificação de textos (NLP)
- Detecção de fraudes bancárias
- Sistemas de recomendação
- Diagnósticos de falhas e DevOps
- Detecção de intrusão (IDS)
- Machine Learning (Naive Bayes)