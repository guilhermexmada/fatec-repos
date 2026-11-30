# Estatística - Aula 11

## Intervalo de Confiança

Vamos problematizar um tópico que já visitamos. Imagine uma equipe de infraestrutura que reporta os tempos de resposta de um microsserviço de autenticação que processa milhões de requisições diárias. 

Medir 100% dos logs seria demorado e custoso. A equipe coleta uma amostra aleatória com 25 requisições e calcula uma média amostral de 200 milissegundos.

- A equipe pode afirmar categoricamente que a média de TODAS as milhões de requisições é EXATAMENTE 200 ms?
- Se a equipe coletar outras 25 requisições aleatórias, a média continuará 200 ms?

Nesse caso, a solução estatística é reportar a média usando um **intervalo de confiança** ao invés de um valor isolado. *Por exemplo, ao invés de 200 ms, o tempo médio real do microsserviço está em um intervalo de confiança de 95%: entre 191,74 ms e 208,26 ms*.

### O que é intervalo de confiança? (IC)

Faixa de valores construída a partir de dados amostrais. Serve para estimar um parâmetro populacional considerando a variabilidade inerente à amostra e ao tamanho da população.

```
# exemplo 

média amostral observada = 200 ms

intervalo de confiança de 95% = [191.74 ms; 208.26 ms]

limite inferior (LI) = 191.74 ms

limite superior (LS) = 208.26 ms

margem de erro (E) = ± 8.26 ms
```

A média amostral isolada pode esconder a variabilidade de um conjunto de dados. Considere o cenário abaixo:

| métrica | API Alpha | API Beta |
| --- | --- | --- |
| média amostral | 200 ms | 200 ms |
| desvio padrão amostral | 5 ms | 40 ms |
| tamanho da amostra | 100 req | 100 req |

Note que usando uma amostra de mesmo tamanho, as APIs obtiveram uma mesma média. Porém, o desvio padrão acusa: Alpha é muito mais estável que Beta. 

Calculando o intervalo de confiança de cada uma, temos Alpha com IC95% = [199,0 ms; 201,0 ms] e Beta com IC95% = [192,1 ms; 207,9 ms]. Portanto, não basta reportar a média das amostras isoladamente - *o intervalo de confiança complementa a média e revela a estabilidade real do sistema*.

### Definições de domínio

- **População**: conjunto total de elementos com a característica de interesse
- **Amostra**: subconjunto representativo extraído da população
- **Parâmetro populacional**: medida numérica que descreve a população inteira (ex: média) sendo fixo e quase sempre desconhecido
- **Estatística/Estimativa Amostral**: medida calculada a partir da amostra (ex: média amostral) que varia entre amostras

| Conceito / Medida      | Símbolo Populacional (Desconhecido) | Símbolo Amostral (Calculado na Prática) |
| ---------------------- | ----------------------------------- | --------------------------------------- |
| Média                  | μ (Mú) — Média Real do Sistema      | x̄ (X-barra) — Média da Amostra         |
| Desvio Padrão          | σ (Sigma) — Desvio Populacional     | s — Desvio Padrão Amostral              |
| Variância              | σ² (Sigma ao quadrado)              | s² (Variância Amostral, ddof=1)         |
| Tamanho do Grupo       | N (Total da População)              | n (Tamanho da Amostra)                  |
| Nível de Significância | α (Alpha) — Ex: 0.05 (5%)           | Nível de Confiança = 1 - α (Ex: 95%)    |

### Anatomia e estrutura do IC

- Estimativa Pontual (x̄): O centro exato do 
intervalo (Média Amostral).
- Margem de Erro (E): A distância do centro 
até qualquer uma das extremidades.
- Limite Inferior (LI): LI = x̄ - E (Mínimo 
valor plausível).
- Limite Superior (LS): LS = x̄ + E (Máximo 
valor plausível).
- Amplitude Total: Amplitude = LS - LI = 2 
× E.
- Fórmula Compacta: IC = x̄ ± E

Eis um exemplo com números reais:

- Suponha x̄ = 200 ms e Margem de Erro E = 
8,26 ms.
- LI = 200 - 8,26 = 191,74 ms
- LS = 200 + 8,26 = 208,26 ms
- Representação Notacional: IC95% = 
[191,74 ms ; 208,26 ms]
- Se a margem de erro aumenta, o intervalo 
fica MAIS LARGO (menor precisão).
- Se a margem de erro diminui, o intervalo 
fica MAIS ESTREITO (maior precisão)

### Erro Padrão de Média (EP)

Enquanto o desvio padrão mede a dispersão dos dados individuais em relação à média, o **erro padrão** mede a variabilidade da média amostral.

Quando o desvio populacional é conhecido, usamos `EP = σ / √n`

Quando o desvio populacional é desconhecido, usamos `EP = s / √n`

O EP traduz o quanto a média amostral oscilaria se repetíssemos diferentes amostragens várias vezes.

**CUIDADO**: Não confunda `s` com `EP`! O desvio padrão estima a oscilação de dados individuais, o erro padrão estima a oscilação da média de uma amostra - e note que EP é sempre menor que s, pois a média de um grupo qualquer é mais estável que dados individuais!

Outra regra importante é a de **dimensionamento amostral**: para diminuir um EP pela metade, quadruplique a amostragem - isso ocorre porque EP varia inversamente proporcional à raiz quadrada do tamanho da amostra (n)

| Tamanho da Amostra (n) | Desvio Padrão (s) | Cálculo do Erro Padrão (EP = s / √n) | Erro Padrão Resultante (EP)             |
| ---------------------- | ----------------- | ------------------------------------ | --------------------------------------- |
| n = 25 requisições     | s = 20 ms         | EP = 20 / √25 = 20 / 5               | 4,00 ms                                 |
| n = 100 requisições    | s = 20 ms         | EP = 20 / √100 = 20 / 10             | 2,00 ms (Reduziu pela METADE!)          |
| n = 400 requisições    | s = 20 ms         | EP = 20 / √400 = 20 / 20             | 1,00 ms (Reduziu novamente pela metade) |
| n = 10.000 requisições | s = 20 ms         | EP = 20 / √10000 = 20 / 100          | 0,20 ms (Estimativa hiperprecisa)       |

### Distribuição t de Student

Distribuição de probabilidade usada em inferências sobre média populacional quando o desvio padrão populacional é desconhecido e precisa ser estimado usando uma amostra.

Seu formato é semelhante à distribuição normal, mas apresenta caudas mais pesadas, especialmente quando a amostra é pequena.

Você pode dar uma olhada [clicando aqui](https://www.ime.unicamp.br/~cnaber/Tabela%20t.pdf).

### Margem de Erro (E)

Produto entre Valor Crítico e Erro Padrão.

```
E = VC * EP
```

Usando a distribuição t de Student, temos: `E = t_{α/2, n-1} * (s / √n)`, sendo que `t` depende de 2 coisas:

- Nível de Confiança (`1 - α`)
- Graus de liberdade (`df = n - 1`) : representa o núm. de observações independentes disponíveis para estimar a variância

Para amostras pequenas (n < 30) a curva t é visivelmente mais achatada. Para amostras grandes (n >= 100) a curva t converge exatamente para a curva normal padrão Z!

Aplicando ao nosso caso da API:
- (n=25, s=20 ms, IC 
95%):
- Graus de Liberdade: df = 25 - 1 = 24
- Valor Crítico t_{0.025; 24} ≈ 2.064
- Erro Padrão: EP = 4 ms
- Margem de Erro: E = 2.064 × 4 = 8.256 
ms ≈ 8.26 ms
- Conclusão: Nossa estimativa é de 200 ms 
com Margem de Erro de ±8.26 ms!

### t de Student x Normal Z

A distribuição t foi criada por William Sealy Gosset (pseudônimo Student) compensa a incerteza adicional de se estimar o desvio populacional `σ` usando o desvio amostral `s`, resultando em caudas mais longas que a curva normal Z.

Sendo assim, podemos usar a equação final para IC (com o desvio populacional desconhecido):

```
IC = x̄ ± t_{α/2, n-1} × ( s / √n )
```

Sendo o limite inferior (LI): `̄- t_{α/2, n-1} × ( s / √n )` e o limite superior (LS): `x̄ + t_{α/2, n-1} × ( s / √n )`.