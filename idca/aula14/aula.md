# ⚙️ Resumo – Aula 14: Motores e Acionamento de Cargas com Arduino

> **Ideia central:** o Arduino é o **cérebro** (dá ordens), o motor é o **músculo** (faz força) e o **driver** é o intermediário que deixa os dois conversarem sem queimar nada.

---

## 1. Objetivos da aula

1. **Diferenciar motores** – conhecer motor DC, servomotor e motor de passo.
2. **Segurança de hardware** – entender por que não se liga motor direto no Arduino.
3. **Papel dos drivers** – usar componentes como **L298N** e **ULN2003** como "pontes de potência".
4. **Controle via código** – programar velocidade, sentido e posição (PWM e bibliotecas).

---

## 2. O cérebro e o músculo: tipos de carga

**Carga elétrica** = qualquer coisa que consome energia para fazer uma função física. Dividimos em dois grupos:

| Tipo | Exemplos | Consumo | Como ligar |
|---|---|---|---|
| **Cargas leves (sinal)** | LEDs, buzzers | Baixo | Direto no Arduino |
| **Cargas pesadas (potência)** | Motores, relés | Alto (precisam de muita corrente) | Precisam de driver + fonte externa |

---

## 3. A regra de ouro da eletrônica

> 🚫 **NUNCA ligue um motor diretamente em um pino digital do Arduino.**

Por dois motivos:

1. **Limite de corrente**
   - Um pino do Arduino fornece no máximo **~40 mA**.
   - Um motor comum pode exigir **500 mA ou mais**, principalmente na partida.
   - É como tentar encher uma caixa d'água com um canudinho.

2. **Picos indutivos**
   - Quando o motor é desligado, ele age como um **gerador** por um instante.
   - Isso manda um **pulso reverso de alta tensão** de volta, capaz de **queimar o microcontrolador**.

---

## 4. A solução: drivers de potência

```
[Arduino] --sinal lógico--> [Driver] --energia--> [Motor]
 (cérebro)                 (mediador)   ↑         (músculo)
                                        |
                              [Fonte externa (ex.: bateria 9V)]
```

- O **Arduino** manda só o **sinal lógico** (a ordem).
- A **fonte externa** fornece a **energia** (a força).
- O **driver** junta os dois: recebe a ordem e libera a energia da fonte para o motor.

---

## 5. Comparando os 3 tipos de motor

| | **Motor DC** | **Servomotor (SG90)** | **Motor de Passo (28BYJ-48)** |
|---|---|---|---|
| **Movimento** | Rotação contínua | Posição angular exata | Passos sucessivos e precisos |
| **Sinal de controle** | Energia / polaridade | Pulso PWM específico | Sequência de acionamento das bobinas |
| **Driver** | L298N / Ponte H | Ligação direta do sinal | Driver próprio (ULN2003) |
| **Aplicações** | Rodas, ventiladores, esteiras | Braços robóticos, direção | Impressoras 3D, CNC |

💡 **Dica para decorar:**
- Quer que **gire sem parar**? → Motor DC
- Quer que **pare num ângulo**? → Servo
- Quer **movimentos minúsculos e precisos**? → Motor de passo

---

## 6. Motor DC e a Ponte H

### Como inverter o sentido de giro?
A **Ponte H** é um circuito com **4 chaves (S1, S2, S3, S4)** organizadas em formato de "H", com o motor no meio.

- **Sentido horário (forward):** fecha **S1 e S4** → a corrente passa pelo motor em um sentido.
- **Sentido anti-horário (reverse):** fecha **S2 e S3** → a corrente passa no sentido contrário.

👉 Fechando as chaves **em diagonal**, invertemos a direção da corrente e, com isso, o giro do motor.

---

## 7. Prática 1: módulo L298N

O **L298N** é um módulo que já traz uma Ponte H pronta.

### Pinos principais

| Pino | Tipo | Função |
|---|---|---|
| **IN1** e **IN2** | Lógica | Definem o **sentido** de giro |
| **ENA** | Lógica (PWM) | Controla a **velocidade** |
| **VCC** | Potência | Recebe a energia da bateria (ex.: +9V) |
| **GND** | Potência | Terra (ligado à bateria **e** ao Arduino) |
| **OUT1** e **OUT2** | Potência | Saídas que alimentam o motor |

### Código: sentido e velocidade

```cpp
digitalWrite(IN1, HIGH);
digitalWrite(IN2, LOW);
// Motor gira num sentido

analogWrite(ENA, 180);
// Velocidade via PWM
```

- `digitalWrite()` → liga/desliga as "chaves" da Ponte H (define o **sentido**).
- `analogWrite()` → usa **PWM** para definir a **velocidade**.

### O que é PWM?
- **PWM** (modulação por largura de pulso) liga e desliga a energia muito rápido.
- O valor vai de **0 a 255**. Quanto maior, mais tempo o sinal fica ligado.
- Exemplo: `180 / 255 ≈ 70%` → o motor recebe cerca de **70% da potência**.
- Na prática, o motor "sente" a **média** desses pulsos, por isso gira mais devagar ou mais rápido.

---

## 8. Por dentro do chip: CI L293D

O **L293D** é um chip (circuito integrado) com **duas Pontes H**: controla o **Motor A** (lado esquerdo) e o **Motor B** (lado direito).

| Pino(s) | Função |
|---|---|
| **1** – Enable A | Ativa a ponte do motor A |
| **2 e 7** – Inputs | Recebem o sinal do Arduino |
| **3 e 6** – Outputs | Vão para o motor A |
| **4, 5, 12, 13** – GND | Terra e dissipação de calor |
| **16** – VCC1 | 5V para a lógica do chip |
| **8** – VCC2 | Potência dos motores (até 36V) |

> Pinos 9 a 15 repetem a mesma lógica para o Motor B.

### Tabela de verdade (canal A)
Condição: **ENA precisa estar em HIGH** para o motor funcionar.

| IN1 | IN2 | O que acontece |
|---|---|---|
| HIGH | LOW | Gira no sentido **horário** |
| LOW | HIGH | Gira no sentido **anti-horário** |
| LOW | LOW | **Parado** (por inércia, solto) |
| HIGH | HIGH | **Parado** (freio elétrico) |

📝 **Nota de engenharia:** em vez de deixar o ENA em HIGH fixo, mande um **PWM (0–255)** com `analogWrite()` para controlar a velocidade.

---

## 9. Servomotor (SG90)

- Diferente do motor DC, o servo **vai até um ângulo exato (0° a 180°) e trava lá**.
- O pino de sinal manda um **pulso codificado** dizendo para qual ângulo ir.

### Fios do SG90

| Cor | Função |
|---|---|
| 🟤 Marrom | GND |
| 🔴 Vermelho | 5V |
| 🟡 Amarelo/Laranja | Sinal |

### Prática 2: biblioteca Servo.h
Você **não precisa calcular os pulsos**: a biblioteca converte o ângulo no pulso certo.

```cpp
#include <Servo.h>
Servo meuServo;

meuServo.attach(9);   // Pino de sinal
meuServo.write(90);   // Move para o centro (90°)
```

Fluxo: `write(90)` → a biblioteca **gera o pulso** → o servo vai para 90°.

> No sketch completo, `attach()` fica dentro do `setup()` e `write()` onde você quiser mover o servo.

---

## 10. Motor de passo

- **Alta precisão:** o eixo se move em **pequenos incrementos (passos)**.
- Dentro dele há **4 bobinas magnéticas** que precisam ser ligadas **em sequência** (1 → 2 → 3 → 4) para puxar o eixo.
- É **obrigatório** usar um driver que faça essa sequência, como o **ULN2003**.

---

## 11. A regra absoluta: GND compartilhado

- Os motores usam **fonte externa** (ex.: bateria 9V); o Arduino usa a **USB** do computador.
- Para o sinal do Arduino ser entendido pelo driver, os dois circuitos precisam de um **ponto de referência comum**.
- 👉 **Ligue o GND do Arduino ao GND do driver/bateria.**

> ⚠️ **OBRIGATÓRIO:** sem essa ligação de GND, o controle **falha**.

---

## 12. Síntese da arquitetura

1. **Separe lógica e potência** – o Arduino pensa (pouca corrente); o driver faz o trabalho pesado (muita corrente).
2. **Escolha o músculo certo** – DC para girar sempre, servo para ângulos exatos, passo para movimentos precisos.
3. **Unifique o referencial** – fontes separadas, mas **sempre um GND em comum**.

---

## 13. Próximos passos: sistemas reativos

O motor é só o **atuador**. A automação de verdade acontece quando juntamos o **músculo** com os **sentidos**:

```
[Sensores] ---> [Arduino] ---> [Motores]
 (entrada)    (processamento)    (saída)
```

### 🎯 Desafio prático
Use **botões** ou um **sensor de luz** para criar um sistema autônomo. Exemplos:
- O motor liga um **ventilador** se a temperatura subir.
- O servo **abre uma cancela** ao detectar algo se aproximando.

---

## ✅ Resumo rápido para revisar

- Pino do Arduino aguenta **~40 mA**; motor pede **500 mA+** → **nunca ligar direto**.
- Motor desligando gera **pico de tensão reverso** → pode queimar o Arduino.
- **Driver** = mediador entre o sinal do Arduino e a energia da fonte.
- **Ponte H** (L298N / L293D): IN1/IN2 definem o **sentido**, ENA com PWM define a **velocidade**.
- **PWM:** 0 a 255 → `180` ≈ 70% da potência.
- **Servo:** ângulo de 0° a 180° com `Servo.h` (`attach` + `write`).
- **Passo:** 4 bobinas em sequência, driver **ULN2003**.
- **GND compartilhado** é obrigatório.