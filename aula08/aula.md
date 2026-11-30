# ICA - Aula 08

## Sensor de Luz

Para utilizar o sensor de luz no Arduino, existe a regra do LDR: quanto mais luz incide sobre ele, menor sua resistência elétrica.

- No escuro: resistência alta, LDR bloqueia corrente
- Sob luz forte: resistência baixa, LDR permite corrente

### Programação no Arduino

Segue o código para ler o valor do sensor, exibindo no monitor serial:

```
int sensor = 0;

void setup() {
    Serial.begin(9600);
}

void loop() {
    sensor = analogRead(A0);

    Serial.print("Valor lido=");
    Serial.println(sensor);

    delay(1000);
}
```