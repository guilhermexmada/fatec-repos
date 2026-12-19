# ICA - Aula 09

## Sensor Ultrassônico

O sensor HC-SR04 é muito comum em projetos com Arduino. Ele permite leituras entre 2 cm e 4 metros, com precisão de 3 mm.

Você pode usá-lo para medir a distância entre o sensor e um objeto qualquer. Seu funcionamento é baseado na emissão de sinais ultrassônicos que aguardam um retorno (*echo*) do sinal. 

Com base no tempo entre envio e retorno, calcula a distância do sensor com o objeto detectado.

O primeiro pulso é de 10µs. Depois, são 8 pulsos de 40 KHz e o sensor passa a aguardar o retorno em nível HIGH.

### Programação no Arduino

Segue código para medir a distância de um objeto qualquer usando o sensor ultrassônico:

```
int ECHO = 8;
int TRIGGER = 9;
int tempo, distancia;

void setup() {
    Serial.begin(9600);
    pinMode(ECHO, INPUT);
    pinMode(TRIGGER, OUTPUT);
}

void loop() {
    digitalWrite(TRIGGER, LOW);
    delay(100);

    digitalWrite(TRIGGER, HIGH);
    delay(100);

    digitalWrite(TRIGGER, LOW);

    tempo = pulseIn(ECHO, HIGH);
    distancia = tempo / 58;

    // 58 é o número 58: tempo total (ida + volta)
    // que o som leva para medir 1 centímetro de distância.

    Serial.print(distancia);
    Serial.println(" cm");

    delay(200);
}
```