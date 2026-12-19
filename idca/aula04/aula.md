# ICA - Aula 03

## Ligando um LED no Arduino

Para ligar um LED no Arduino Uno, vamos considerar alguns componentes necessários:

- Protoboard
- LED de 5 mm
- Resistor de 100 ohms
- Fios jumper

### Protoboard

![Imagem de protoboard](image.png)

Consiste numa placa reutilizável com uma série de furos em grade, os quais são conectados por uma tira de metal condutivo.

As tiras no topo e na base da placa correm em paralelo à placa. (-) é a trilha do barramento terra e (+) é a trilha do barramento de alimentação.

As tiras no meio da placa correm na direção oposta e servem para conectar os componentes ao terra ou à alimentação.

O barramento terra da protoboard geralmente conecta-se ao pino GND do Arduino, e o barramento de alimentação ao pino 5V ou qualquer outra fonte disponível.

### LED

![Imagem de LED](image-1.png)

*Light Emmit Diode* é um dispositivo que permite corrente unidirecional. Se a corrente tenta retornar no sentido oposto, o diodo impede. 

Diodos previnem conexões acidentais da alimentação ou do terra aos terminais de um circuito, o que danificaria componentes.

O LED de 5 mm tem 2 terminais com comprimentos diferentes: o terminal mais comprido e reto (anôdo) conecta-se à alimentação, enquanto o terminal mais curto e curvo (cátodo) conecta-se ao terra.

### Programação no Arduino

A maioria dos scripts de Arduino utiliza a linguagem C. Geralmente usa 2 blocos principais:

```
void setup(){
    # bloco lido 1 vez na execução do script
    # declarações de variáveis
    # configurações de pinos
    # inicialização de comunicação serial
}
void loop(){
    # bloco lido repetidamente do início ao fim
    # leitura constante de pinos I/O
    # execução de comandos
}
```

São os tipos de variáveis em C:

- void
- boolean
- char
- unsigned char
- byte
- int
- unsigned int
- word
- long
- unsigned long
- short
- float
- double

Código para acender e apagar um led no pino 13, de segundo em segundo:

```
int ledPino = 13;
void setup(){
    pinMode(ledPino, OUTPUT);
}
void loop(){
    digitalWrite(ledPino, HIGH);
    delay(1000);
    digitalWrite(ledPino, LOW);
    delay(1000);
}
```