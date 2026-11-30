# 📟 Resumo – Aula 13: Teclado Numérico Matricial com Arduino

> **Ideia central:** o teclado matricial é uma forma inteligente de ligar muitas teclas ao Arduino usando poucos pinos. O Arduino "varre" o teclado o tempo todo para descobrir qual tecla foi apertada.

---

## 1. O que é um teclado matricial?

- É um **dispositivo de entrada**: serve para digitar **números, letras e comandos** em sistemas eletrônicos.
- Modelos mais comuns:
  - **4x4** → 16 teclas (0–9, A, B, C, D, `*` e `#`)
  - **3x4** → 12 teclas (0–9, `*` e `#`)
- **Onde aparece no dia a dia:**
  - Catracas e sistemas de controle de acesso
  - Fechaduras eletrônicas
  - Alarmes residenciais
  - Caixas eletrônicos
  - Painéis de controle e equipamentos industriais

---

## 2. Por que usar uma matriz? (O problema da escala)

Imagine ligar cada tecla em um pino separado:

| Abordagem | Como funciona | 16 teclas usam... | Resultado |
|---|---|---|---|
| **Tradicional** | Cada tecla tem seu próprio fio | **16 pinos** | ❌ Inviável: esgota as portas digitais do Arduino e vira um "emaranhado" de fios |
| **Matricial** | Teclas organizadas em linhas × colunas | **8 pinos** (4 linhas + 4 colunas) | ✅ Economia de 50% dos pinos |

💡 **Regra prática:** nº de pinos = nº de linhas + nº de colunas.
- 4x4 → 4 + 4 = **8 pinos**
- 3x4 → 3 + 4 = **7 pinos**

---

## 3. A "matemática" da matriz 4x4

O teclado é uma grade de fios: **4 linhas (L1–L4)** cruzando **4 colunas (C1–C4)**.

```
        C1   C2   C3   C4
  L1 →  1    2    3    A
  L2 →  4    5    6    B
  L3 →  7    8    9    C
  L4 →  *    0    #    D
```

- Cada tecla funciona como uma **ponte** (um interruptor) entre **uma linha e uma coluna**.
- Ao apertar uma tecla, ela **fecha o circuito** naquele cruzamento exato.
- Exemplo: apertar **5** liga a **L2** com a **C2**.

---

## 4. O algoritmo de varredura (scanning)

É assim que o Arduino descobre qual tecla foi apertada. É um ciclo que se repete **milhares de vezes por segundo**:

1. **Ativa uma linha** – manda sinal para uma linha de cada vez.
2. **Verifica as colunas** – lê todas as colunas para ver se alguma recebeu o sinal.
3. **Identifica a tecla** – se a linha X "aparece" na coluna Y, a tecla é o cruzamento (X, Y).
4. **Executa a ação** – faz algo com a tecla (ex.: `print("Tecla 1 pressionada")`).

Depois volta ao passo 1 com a próxima linha. Como é muito rápido, parece instantâneo para nós.

---

## 5. Ligação física (mapeamento de hardware)

Tabela de roteamento usada na aula (Arduino Uno):

| Teclado | Pino do Arduino |
|---|---|
| Linha 1 (R1) | 9 |
| Linha 2 (R2) | 8 |
| Linha 3 (R3) | 7 |
| Linha 4 (R4) | 6 |
| Coluna 1 (C1) | 5 |
| Coluna 2 (C2) | 4 |
| Coluna 3 (C3) | 3 |
| Coluna 4 (C4) | 2 |

⚠️ **Atenção:** a ordem dos terminais pode mudar conforme o fabricante do teclado. **Sempre confira** quais fios são linhas e quais são colunas no seu componente.

---

## 6. Biblioteca Keypad (o "motor lógico")

A biblioteca **Keypad.h** faz toda a varredura por você — você não precisa programar o ciclo da seção 4 na mão.

### Como instalar na IDE do Arduino
1. Menu **Sketch**
2. **Include Library** (Incluir Biblioteca)
3. **Manage Libraries** (Gerenciar Bibliotecas) → pesquise por **"Keypad"** e instale

### Os 4 "pilares" (parâmetros) da biblioteca

| Parâmetro | O que é |
|---|---|
| `teclas` | Um mapa 2D (matriz) com os caracteres de cada tecla |
| `pinosLinhas` | Array com os pinos das linhas → `{9, 8, 7, 6}` |
| `pinosColunas` | Array com os pinos das colunas → `{5, 4, 3, 2}` |
| `makeKeymap()` | Função que "compila" (converte) o mapa de teclas para a biblioteca |

---

## 7. Código: leitura básica

```cpp
#include <Keypad.h>

const byte LINHAS = 4;
const byte COLUNAS = 4;

// Matriz virtual: espelha a disposição física das teclas
char teclas[LINHAS][COLUNAS] = {
  {'1', '2', '3', 'A'},
  {'4', '5', '6', 'B'},
  {'7', '8', '9', 'C'},
  {'*', '0', '#', 'D'}
};

byte pinosLinhas[LINHAS]   = {9, 8, 7, 6};
byte pinosColunas[COLUNAS] = {5, 4, 3, 2};

// Instanciação: conecta o mapa lógico aos pinos físicos
Keypad teclado = Keypad(makeKeymap(teclas), pinosLinhas, pinosColunas, LINHAS, COLUNAS);

void setup() {
  Serial.begin(9600);
}

void loop() {
  char tecla = teclado.getKey();   // O gatilho: varre a matriz
  if (tecla) {                     // Só entra se alguma tecla foi apertada
    Serial.println(tecla);
  }
}
```

**Entendendo as 3 partes importantes:**
- **Matriz virtual (`teclas`)** → é um "desenho" do teclado dentro do código.
- **Instanciação (`Keypad teclado = ...`)** → liga esse desenho aos pinos reais.
- **`getKey()`** → faz a varredura e devolve a tecla pressionada (ou nada, se nenhuma foi apertada).

> As linhas `const byte LINHAS/COLUNAS`, os arrays de pinos e o `setup()` não aparecem todos no slide, mas são necessários para o código compilar.

---

## 8. Lógica de sistema: senha (máquina de estados)

Fluxo de um sistema de senha, a cada tecla apertada:

- **É um número (0–9)?** → adiciona à variável `senhaDigitada` e espera a próxima tecla.
- **É a tecla `*`?** → **limpa** `senhaDigitada` (funciona como "apagar"/"Clear").
- **É a tecla `#`?** → **inicia a validação**:
  - Compara `senhaDigitada` com a senha correta (ex.: `"1234"`)
  - **Iguais** → ✅ `ACESSO PERMITIDO`
  - **Diferentes** → ❌ `SENHA INCORRETA`
  - Em ambos os casos, limpa a senha digitada para a próxima tentativa.

### Código da validação condicional

```cpp
String senhaCorreta = "1234";
String senhaDigitada = "";

// dentro do loop(), depois de ler a tecla:
if (tecla >= '0' && tecla <= '9') {
  senhaDigitada += tecla;           // Concatenação: junta os dígitos
}
else if (tecla == '*') {
  senhaDigitada = "";               // Reset: apaga tudo
}
else if (tecla == '#') {            // Gatilho de verificação
  if (senhaDigitada == senhaCorreta) {
    Serial.println("ACESSO PERMITIDO");
  } else {
    Serial.println("SENHA INCORRETA");
  }
  senhaDigitada = "";
}
```

💡 `tecla >= '0' && tecla <= '9'` funciona porque os caracteres numéricos são sequenciais na tabela ASCII.

---

## 9. Arquitetura de sistemas integrados

Todo sistema embarcado segue o modelo **Entrada → Processamento → Saída**:

| Entrada | Processamento | Saída |
|---|---|---|
| **Teclado matricial** (interface do usuário) | **Arduino Uno** (lógica e validação) | **Display LCD** (menus e status) <br> **LEDs** (sinalização de acesso) <br> **Buzzer** (aviso sonoro) |

👉 O teclado é a **porta de entrada lógica** que dispara todos os outros atuadores do sistema.

---

## 10. Desafio prático: sistema de controle de acesso

### Requisitos obrigatórios
- [ ] Capturar números pelo teclado
- [ ] Usar `#` para **confirmar** a entrada
- [ ] Usar `*` para **apagar** a entrada
- [ ] Comparar com uma senha predefinida
- [ ] Mostrar o status no **Monitor Serial**

### Desafio opcional (nível hard)
Adicionar feedback visual e sonoro com LEDs e buzzer:
- 🟢 **LED verde** = acesso permitido
- 🔴 **LED vermelho** = senha incorreta

---

## ✅ Resumo rápido para revisar

- Matriz = linhas × colunas → **economiza pinos** (4x4 usa 8, não 16).
- Cada tecla liga **uma linha a uma coluna**.
- O Arduino descobre a tecla por **varredura** contínua.
- A biblioteca **Keypad.h** faz a varredura; você só chama `getKey()`.
- Senha: números **acumulam**, `*` **apaga**, `#` **valida**.
- Sempre confira a **ordem dos pinos** do seu teclado.