# **Display LCD no Arduino UNO**

## **1. O que é um display LCD?**

O **LCD (Liquid Crystal Display)** é um componente eletrônico utilizado para exibir informações em formato de texto, números e caracteres.

No Arduino UNO, um dos modelos mais comuns é o **LCD 16x2**, que possui:

- **16 colunas:** quantidade de caracteres por linha.
- **2 linhas:** quantidade de linhas disponíveis.
- **32 caracteres:** capacidade total de exibição simultânea.

[LCD 16×2 Pin Configuration, Working & Applications  – Robocraze](https://images.openai.com/static-rsc-4/b6Brc8iWjzv-Y58QgSVWvsvZ2cejjrlqaenbuYqdTXqejTDQ3pLI9iHfPXs-Yud7RtdRWOmEeJ4T93yIQfxQBmYxaLEw_8mY4JUlZ2PZJfbGAaWvWWGd7iv7kFtzbpCwb8VbvbZsao3TRJQGiisSBnDLElvHEYe63zuIswN_QOA?purpose=inline)

[LCD 1602 With Arduino Uno R3 : 6 Steps - Instructables](https://images.openai.com/static-rsc-4/dCVkesm00ItpV1ejrmIWbjIWAe7goR-utL6FNOk56BL2C78qWQuRoEdfg8SqYjt2ho2fLEO2xTg7CPFEBSc6IOjCtUkQED0zFOC4amJCC2q6WJwJmp5G76JvvabciAfMSBBPUqFQglBtcLJdU19yyNpMeuCHc6l1YuBcpHwRgJM?purpose=inline)

[SunFounder LCD1602 Module 16x2 Character Display 5V Blue Backlight                              –         Electroeshop](https://images.openai.com/static-rsc-4/dE_It0HKGGg53fy5V2RA1e1M_qCFf_L3cmXGeevHUtdoz5zys-NNXEr6Lsx7fJmtixrjrg8Ykp1O6_5M4cDRhzmkCpm-bwEduDmQmgOxvyhXHtrGcNe8j-hu5SMk_66zWt9WIQ8m5FcrYTu-9iw5ke0M6kxQ5b1n6EeV_2AZWAg?purpose=inline)

6

## **2. Como funciona?**

O display LCD recebe comandos e dados enviados pelo Arduino através de sinais elétricos.

Seu funcionamento básico ocorre em três etapas:

1. **Inicialização:** o Arduino configura o display, definindo suas dimensões e modo de funcionamento.
2. **Envio de dados:** o Arduino transmite os caracteres ou comandos que devem ser exibidos.
3. **Exibição:** o LCD apresenta as informações na tela.

O Arduino utiliza uma biblioteca chamada `LiquidCrystal`, que facilita a comunicação e dispensa a necessidade de controlar diretamente todos os sinais elétricos do display.

## **3. Conexões com o Arduino UNO**

O LCD 16x2 tradicional possui 16 pinos. A conexão mais comum utiliza o modo de comunicação de 4 bits, reduzindo a quantidade de pinos digitais necessários.

[How to Use an LCD Display - Arduino Tutorial : 5 Steps (with Pictures) - Instructables](https://images.openai.com/static-rsc-4/MNkoBz4HoqRhXy8z0daY9G-4trrPe4e-WYJZxhA4nWM99AZEr30bpOuio8p6YprEydvbTRUB2zIlSPdVcbP4mSjloLEZyoLs3PCnxqev5V_se7LAK-6DC_vNWUWMyUy8vFiKBP5LQ9pXod5SFzGVmFzeoz3abLiEmMir8WwGXKc?purpose=inline)

[instructables.com](https://www.instructables.com/How-to-use-an-LCD-displays-Arduino-Tutorial/?utm_source=chatgpt.com)

### **Tabela de conexões**

| Pino LCD | Função                                | Arduino UNO          |
| -------- | ------------------------------------- | -------------------- |
| VSS      | Alimentação negativa (GND)            | GND                  |
| VDD      | Alimentação positiva                  | 5V                   |
| VO       | Controle de contraste                 | Potenciômetro        |
| RS       | Seleção de registrador                | Pino 12              |
| RW       | Leitura/Escrita                       | GND                  |
| E        | Habilitação                           | Pino 11              |
| D0–D3    | Dados (não utilizados no modo 4 bits) | —                    |
| D4       | Dados                                 | Pino 5               |
| D5       | Dados                                 | Pino 4               |
| D6       | Dados                                 | Pino 3               |
| D7       | Dados                                 | Pino 2               |
| A        | Backlight positivo                    | 5V (conforme módulo) |
| K        | Backlight negativo                    | GND                  |

**Observações:**

- O potenciômetro conectado ao pino VO permite ajustar o contraste da tela.
- Os pinos D0 a D3 não são utilizados no modo de 4 bits.
- O pino RW geralmente é conectado diretamente ao GND, pois o Arduino apenas envia informações ao display.
- Verifique a necessidade de resistor para a iluminação de fundo (backlight) conforme o módulo utilizado.

## **4. Biblioteca LiquidCrystal**

Para controlar o LCD, utilizamos a biblioteca `LiquidCrystal`, normalmente já disponível na IDE do Arduino.

```
#include <LiquidCrystal.h>
```

### **Principais funções**

| Função                         | Descrição                                       |
| ------------------------------ | ----------------------------------------------- |
| `LiquidCrystal()`              | Configura os pinos de comunicação do LCD.       |
| `lcd.begin(16, 2)`             | Inicializa o display com 16 colunas e 2 linhas. |
| `lcd.print()`                  | Exibe textos ou números.                        |
| `lcd.setCursor(coluna, linha)` | Define a posição do cursor.                     |
| `lcd.clear()`                  | Limpa o conteúdo da tela.                       |
| `lcd.home()`                   | Retorna o cursor à posição inicial.             |
| `lcd.noDisplay()`              | Desliga temporariamente a exibição.             |
| `lcd.display()`                | Liga novamente a exibição.                      |

## **5. Exemplo prático de código**

O exemplo abaixo exibe uma mensagem nas duas linhas do LCD.

```
#include <LiquidCrystal.h>

// Configuração dos pinos
LiquidCrystal lcd(12, 11, 5, 4, 3, 2);

void setup() {
    lcd.begin(16, 2);

    lcd.setCursor(0, 0);
    lcd.print("Ola, Arduino!");

    lcd.setCursor(0, 1);
    lcd.print("Display LCD");
}

void loop() {

}
```

### **Entendendo o código**

- `#include <LiquidCrystal.h>`: importa a biblioteca.
- `LiquidCrystal lcd(12, 11, 5, 4, 3, 2)`: configura os pinos RS, E, D4, D5, D6 e D7.
- `lcd.begin(16, 2)`: inicializa o display.
- `lcd.setCursor(0, 0)`: posiciona o cursor na primeira coluna da primeira linha.
- `lcd.print()`: escreve a mensagem no display.

[LCD (Liquid Crystal Display) - Hackster.io](https://images.openai.com/static-rsc-4/xjtiz738SpuFvw40tKO62rXp50YIpt9lgJEA60rmlTJaYcXi8JHz768egXLl9F7YHCg5ZgNXgPBgWtheVplDYLXq-kOtg-BgrXkAx0TKCXPMwo8j5eLB-kh48mKqjCOyZ2PiL6osCTNi1K5T812Jbf0QeBePlW75QluzWlt3NNA?purpose=inline)

[hackster.io](https://www.hackster.io/Microbob/lcd-liquid-crystal-display-e72c74?utm_source=chatgpt.com)

## **6. Principais casos de uso**

O display LCD permite que projetos com Arduino apresentem informações diretamente ao usuário, sem depender de um computador ou Monitor Serial.

Algumas aplicações comuns:

[DC 3.3V HD44780 1602 LCD Display Module 16x2 Character LCM Blue Blacklight,Shenzhen HiLetgo Technology Co., Ltd](https://images.openai.com/static-rsc-4/i8dzg1EI3eRVqamAAZb5pWBMVGcbXcy5QyGkU6fxCyqpqvdFSyOQv8_iXTKCNA5wqcKMJ9QhZCQYDkbvBRhqPWp6LNKrF8R-a18lW_XeYjLvMw0EUmcls4sMXSGcmXyht2BuUv4dmaTQcvC4zOou3gmB1zDHm0zeJWCGDQBpEUk?purpose=inline)

**1. Monitoramento de temperatura**

Exibir a temperatura e a umidade capturadas por sensores, como DHT11 e DHT22.

[First Steps with the Arduino-UNO R3 | Maker, MakerED, Coding | Super Starter Kit UNO R3 Project | LCD and Sensors Project | EDU: Digital CitiZENship, CyberSecurity, eSkills, Modern EDU  by Gust MEES](https://images.openai.com/static-rsc-4/GxSD-O5ZBjJyMPoc6_7VBoOKhFFqFMv2n7cae81NVdr1NM9g0j3E3YC3wTd-E_KdqZAmzJw26SSiOG0EwGda2ydauMz272YKXK1I4cKN2y9KOpHbN_LRXT3J_-_UnRvmdk__76l_Vvy8lcFlTiXB34670I60z_aB97xPagAOz9s?purpose=inline)

**2. Medição de distância**

Exibir a distância detectada por sensores ultrassônicos, como o HC-SR04.

[¿Cómo mostrar la hora con una pantalla LCD en Arduino? - Kelai](https://images.openai.com/static-rsc-4/JxBLW_70couY6qL5jdlWp0o94IFpnv8oBTgdePs1q0p-7oHgFynOv-8BupaUOTiQxjWC-5ClcQpTLB39B2V2BFEWzhRtX_5dWOl7crYG372cCpTG0cwqwlXEaot7bMpO12lSSna2a5UtdqTg-tWOS_5etPR-U9Qno2ZjMxoCV-Q?purpose=inline)

**3. Relógios digitais**

Mostrar horários, minutos e segundos utilizando um módulo RTC.

[Arduino Tutorial - LDC - Menu - Instructables](https://images.openai.com/static-rsc-4/axzWrcddVQQ4IsW3BT9vH5Fh26SiwLRXli5v_hiTJWjEspJOsPO4UG607IGYgMBQhIbAQ0zfPmlshgwGJ62iaZubaXqmeCiAUL9eNBzwXOW0E7XxkqGZ7KT5QA3LBQCvwEJLdzgIUe0qBHS_dZ-VXsaxwbjP5IfXQG_z5ODqvHM?purpose=inline)

**4. Menus interativos**

Criar menus controlados por botões para navegar entre opções e configurações.

[Simple Arduino Voltmeter Project with Circuit & Code](https://images.openai.com/static-rsc-4/30BneW5Ubyc5il1oOLHigJWZknVXCEGisBtLOiN0XdYsquxZf-9ll7MlDFwqYAh73s8t6VvWqiT34eKjxYikf9HGd1d588xsCgRVRBXpPuokZA4L6HW_W2o4oV5rmg80n_rKhUF7nYou1tS7ZrR9ZAuA70Awep_cZKCnoMIRuy8?purpose=inline)

**5. Monitoramento de grandezas elétricas**

Exibir valores de tensão, corrente e outras medições realizadas por sensores.

## **7. LCD convencional vs. LCD com módulo I2C**

Existem duas formas bastante comuns de conectar um LCD ao Arduino:

[Basic 16x2 Character LCD - White on Blue 5V (with Headers)](https://images.openai.com/static-rsc-4/UfDGokCB2V4ce56KltJ26fahsAJWYAs57MUA8PKsd0vwYp0zsH39Z-9eIu61Co4fPjFeJ7ASzBE5XPDdrlaTy6zwE5SZd0p6IAqMJ-THmS8x5uhQKObdrrlCwFJE2a5oEQaAkI1Yfl7o3iTv798TZZdxU3ulwbmh2msradPBwu8?purpose=inline)

**LCD convencional**

- Utiliza vários pinos digitais.
- Comunicação paralela.
- Exige mais conexões físicas.

[Water level detector using esp8266 - #6 by Dee_Bugger - Education - Arduino Forum](https://images.openai.com/static-rsc-4/idP8DJwDfkfWOVKE3joYZUHrORM7CQhekX2hcT2PRVOJ2ebkk3d3Z64kMt05uy9J4eu8bnUmjYRMM2iFU31i58HPEUOKe3pt88-7mx7-csIAlqoD6A8LT0mf_ObjkTFkzrLy-05npODX8ZrDUPcpjo1Ux4ApApyZ2PH75dum-14?purpose=inline)

**LCD com I2C**

- Utiliza apenas dois pinos de comunicação.
- SDA e SCL.
- Simplifica a montagem.

No Arduino UNO, as conexões I2C são:

| Pino I2C | Arduino UNO |
| -------- | ----------- |
| SDA      | A4          |
| SCL      | A5          |
| VCC      | 5V          |
| GND      | GND         |

O módulo I2C utiliza um circuito expansor de portas, geralmente PCF8574, para reduzir a quantidade de conexões necessárias.

## **8. Resumo para revisão**

| Conceito          | O que lembrar                    |
| ----------------- | -------------------------------- |
| LCD               | Display de cristal líquido       |
| LCD 16x2          | 16 colunas e 2 linhas            |
| `LiquidCrystal`   | Biblioteca de controle           |
| `lcd.begin()`     | Inicializa o display             |
| `lcd.print()`     | Exibe informações                |
| `lcd.setCursor()` | Posiciona o cursor               |
| `lcd.clear()`     | Limpa a tela                     |
| I2C               | Comunicação utilizando SDA e SCL |
| Potenciômetro     | Ajusta o contraste               |

**Ideia principal:** O display LCD funciona como uma interface visual entre o Arduino e o usuário, permitindo apresentar em tempo real os dados capturados por sensores, estados de componentes e informações processadas pelo programa.