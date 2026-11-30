# ICA - Aula 05

## Comunicação Serial

Comunicação bit-a-bit refere-se a um tipo de
comunicação em que os dados são transmitidos ou
recebidos de forma sequencial, bit por bit, em
oposição à comunicação paralela, onde vários bits
são transmitidos simultaneamente por vários
canais. 

Na comunicação serial, como a utilizada no
Arduino através da USB, os dados são enviados ou
recebidos bit-a-bit ao longo de um único canal de
comunicação - no Arduino ela é *full-duplex assíncrona*.

### Categorias de comunicação

Em sistemas de comunicação, existem três categorias 
básicas:

- **Full-duplex**: Existem fios separados para enviar (TX) e 
receber (RX) dados. Como os caminhos são 
independentes, o Arduino pode "falar" e "ouvir" ao 
mesmo tempo, sem que uma ação atrapalhe a outra.
- **Half-duplex**:  O Half-duplex seria como um 
Walkie-Talkie. Você precisa apertar um botão para falar e 
soltar para ouvir; se os dois falarem ao mesmo tempo, a 
mensagem trava. Significa que não há um maestro (um sinal de clock) regendo o 
tempo exato de cada bit.

Na comunicação assíncrona, os dois dispositivos combinam a 
velocidade antes de começar (ex: 9600 bps). Também usam bits especiais: *start bit* e *stop bit*.

A desvantagem é que, se a velocidade (baud rate) configurada no 
Arduino for diferente da do computador, você verá apenas 
símbolos estranhos (o famoso "lixo" no Monitor Serial).

Por exemplo, ao conectar o Arduino a um computador via USB,
você pode enviar comandos para o Arduino (como leituras de
sensores, ativação de saídas, etc.) e também receber dados do
Arduino (como respostas, leituras de sensores, etc.) ao mesmo
tempo, tornando a comunicação bidirecional possível.

E a comunicação é assíncrona porque não é necessário um sinal
de clock global para sincronizar a transmissão e recepção de
dados, sendo utilizado um método de sinalização de início e fim
de cada byte transmitido.

### Monitor Serial

**Bit rate** ou taxa de bits é uma medida de transmissão expressa em bits por segundo (bps)

Em termos simples, é a velocidade de comunicação dos dados. Quanto mais alto, mais rápida será a transferência e melhor será a qualidade da transmissão.

Segue o código para exibir o que for digitado no monitor serial:

```
byte valordigitado;

void setup() {
    Serial.begin(9600);
}

void loop() {
    if (Serial.available()) {
        valordigitado = Serial.read();
        Serial.write(valordigitado);
    }
}
```