# Estatística - Aula 11

## Distribuição Normal

Como se calcula a probabilidade de um tempo de resposta de uma API estar abaixo de determinado valor, quando essa V.A. contínua segue uma distribuição normal?

Por exemplo, imagine uma equipe de engenharia que monitora os tempos de respostas de uma API. Após milhares de medições, observou-se um tempo médio de resposta igual a 200 ms, com desvio padrão de 20 ms.

- Qual a probabilidade de uma resposta demorar menos de 220 ms? P(X < 220)
- Qual a probabilidade de uma resposta demorar mais de 240 ms? P(X > 220)
- Um tempo de resposta de 260 ms é comum ou atípico? (anomalia?)

### O que é distribuição normal?

**Distribuição Normal ou Gaussiana** é uma distribuição de probabilidade contínua caracterizada por uma curva simétrica em formato de sino.

Representa variáveis que se concentram fortemente ao redor da média, diminuindo de frequência conforme se afastam do centro.

```
f(x) = (1 / (σ * √(2π))) * exp(-1/2 * ((x - μ) / σ)^2)
```

- **Simetria perfeita**: a curva é perfeitamente simétrica em relação ao centro (média), ou seja, um lado é espelho do outro
- **Coincidência das medidas**: média = mediana = moda
- **Unimodalidade**: possui 1 único pico central exatamente em cima da média populacional (μ)
- **Área total**: é igual a 1 ou 100%, representando a probabilidade total de Ω
- **Assíntota Horizontal**: a curva se aproxima do eixo horizontal (x) infinitamente nas extremidades, sem nunca tocá-lo

### Parâmetros da Normal

- Média populacional (μ): indica o centro de simetria e a localiza da curva no eixo X
- Deslocar μ move a curva para esquerda ou para direita sem alterar sua forma
- Desvio padrão populacional (σ): mapeia o grau de dispersão dos dados em torno do centro
- σ maior = curva mais aberta e achatada (maior variabilidade/volatilidade)
- σ menor = curva mais estreita e alta (maior estabilidade/concentração)

### Representação e Notação Matemática

```
X ~ N(μ, σ²)

# aplicando ao exemplo
x = tempo de resposta
μ = 200 ms
σ = 20 ms -> σ² (variância) = 400

Notação formal da API: X ~ N(200, 400)
```

**CUIDADO**: o segundo parâmetro é a variância, não o desvio padrão.

### Área sob a curva 

Sempre é exatamente igual a 1 ou 100%.

```
P(-∞ < X < +∞) = 1.00 (100%)
```

A probabilidade de X assumir um valor dentro 
de um intervalo [a, b] corresponde exatamente 
à área sob a curva normal delimitada entre a e 
b.
Exemplo: P(180 < X < 220) é a área entre 180 
ms e 220 ms.

Como a curva é simétrica em relação à média μ:
- P(X < μ) = 0,50 (50% de probabilidade abaixo 
da média)
- P(X > μ) = 0,50 (50% de probabilidade acima 
da média)
Essa simetria simplifica imensamente os cálculos 
de cauda.

### Regra empírica dos 3 sigmas (68-95-99.7)

68,27% dos dados
Intervalo: μ ± 1σ
Aproximadamente 68% dos 
valores estão situados a no 
máximo 1 desvio padrão de 
distância da média.

95,45% dos dados
Intervalo: μ ± 2σ
Aproximadamente 95% dos 
valores estão situados a no 
máximo 2 desvios padrão de 
distância da média.

99,73% dos dados
Intervalo: μ ± 3σ
Aproximadamente 99,7% de 
todos os valores estão 
contidos a no máximo 3 
desvios padrão da média.

### Escore Z

Medida estatística de quantos desvios padrão um determinado valor está acima ou abaixo da média.

```
Z = (X - μ) / σ
```

Isso elimina as unidades de medida originais (ms, MB, %, etc.) e mapeia qualquer distribuição normal para normal padrão.

- Z = 0 : igual à média
- Z > 0 : acima da média
- Z < 0 : abaixo da média

- |Z| ≤ 1: Valor típico/esperado (68% dos casos)
- 1 < |Z| ≤ 2: Moderadamente distante (27% dos casos)
- |Z| > 3: Valor altamente atípico / candidato a outlier (menos de 0,3% dos casos)
