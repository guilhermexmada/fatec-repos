# ICA - Aula 02

## Introdução à Elétrica Básica

A eletrônica está fundamentada sobre os conceitos de
tensão, corrente e resistência.

- **Tensão**: energia potencial armazenada numa pilha ou bateria que flui, por um meio condutor, entre 2 polos de diferentes potenciais, quando um circuito é fechado.
- **Corrente Elétrica**: movimentação ordenada das cargas elétricas através de um meio condutor.
- **Sentido real**: direção do movimento físico dos elétrons, do polo de menor potencial para o de maior potencial (-) -> (+)
- **Sentido convencional**: direção considerada das cargas positivas, do polo de maior potencial para o de menor potencial (+) -> (-), usado para fins didáticos
- **Corrente Elétrica Contínua**: pilhas, baterias e outros materiais com polos positivo e negativo
- **Corrente Elétrica Alternada**: tomadas com alimentação de 110V ou 220V

### Corrente

A corrente elétrica é o fluxo de energia "correndo" por um fio condutor. Esse fluxo pode encontrar "obstáculos" que oferecem certa **resistência** à passagem das cargas.

A tensão (Volt) "empurra" as cargas. A corrente (Ampere) é quem realiza o trabalho (acende luz, gira motor) sempre em movimento. Já a resistência (Ohm) é o "obstáculo" no caminho, sendo desde um fio ruim até um material útil para, por exemplo, gerar calor no chuveiro.

### Resistência

Resistência elétrica é a capacidade de um corpo qualquer se opor à passagem de 
corrente elétrica, medida em Ohms (Ω)

Resistores são componentes cujo material se opõe à passagem de corrente.

### Lei de Ohm

Imagine que o pino digital 10 do Arduino está emitindo 5V de tensão, induzindo uma corrente contínua de 40 mA. Você vai posicionar um LED que requer uma voltagem de 2V e uma corrente de 35 mA. Portanto, precisa de um resistor que reduza a tensão de 5V para 2V e a corrente de 40 mA para 35 mA.

**CUIDADO**: nunca use um resistor mais baixo que o necessário - isso fará fluir corrente demais para o componente, danificando-o permanentemente.

O cálculo da resistência é dado por:

```
R = (VS - VL) / I

VS = voltagem/tensão fornecida
VL = voltagem/tensão do componente
I = corrente do componente

# exemplo : led

VS = 5V
VL = 2V
I = 35 mA

R = (5 - 2) / 0.035 = 85.71 
# nesse caso, utilizaria-se um resistor de 100 ohms
```

Um resistor é pequeno demais para conter informações de 
fácil leitura, por isso, resistores utilizam um código de cores.

| Cor      | Primeira Faixa | Segunda Faixa | Terceira Faixa (Multiplicador) | Quarta Faixa (Tolerância) |
| -------- | -------------- | ------------- | ------------------------------ | ------------------------- |
| Preto    | 0              | 0             | ×10⁰                           | —                         |
| Marrom   | 1              | 1             | ×10¹                           | ±1%                       |
| Vermelho | 2              | 2             | ×10²                           | ±2%                       |
| Laranja  | 3              | 3             | ×10³                           | —                         |
| Amarelo  | 4              | 4             | ×10⁴                           | —                         |
| Verde    | 5              | 5             | ×10⁵                           | ±0,5%                     |
| Azul     | 6              | 6             | ×10⁶                           | ±0,25%                    |
| Violeta  | 7              | 7             | ×10⁷                           | ±0,1%                     |
| Cinza    | 8              | 8             | ×10⁸                           | ±0,05%                    |
| Branco   | 9              | 9             | ×10⁹                           | —                         |
| Dourado  | —              | —             | ×10⁻¹                          | ±5%                       |
| Prata    | —              | —             | ×10⁻²                          | ±10%                      |
| Nenhuma  | —              | —             | —                              | ±20%                      |