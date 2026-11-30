# ICA - Aula 07

## Potenciômetro

Tipo de resistor variável que é comumente usado em 
eletrônica para ajustar a resistência em um circuito, controlando a quantidade 
de corrente que passa por ele.

Pode controlar intensidade de LEDs, ajustar o volume de um áudio, fornecer entradas analógicas para serem lidas pelo microcontrolador, etc.

### Conectado às entradas analógicas

Quando você liga um potênciometro numa entrada analógica, o valor de tensão fornecido pelo componente varia, mas é traduzido num valor entre 0 e 1023 pelo Arduino.

Isso se deve ao *conversor ADC (Analog-to-Digital Converter)* que converte um sinal analógico contínuo em um valor digital que o microcontrolador entende.

Segue código para controlar um LED usando um potenciômetro:

```
int pot = A5;
int led = 13;
int valmed = 0;

void setup()
{
    pinMode(led, OUTPUT);
}

void loop()
{
    valmed = analogRead(pot);

    digitalWrite(led, HIGH);
    delay(valmed);

    digitalWrite(led, LOW);
    delay(valmed);
}
```

### Função Map

`map()` transforma uma sequência de números em outra: 

```
map(variavel, do menor valor, do maior valor, para menor valor, para maior valor)

# exemplo
map(A5, 0, 1023, 255, 700);
```

### PWM

Pino digital *Pulse Width Modulation* que pode gerar um sinal de saída com diferentes larguras de pulso. Ele modula a largura dos pulsos elétricos para controlar a potência dos componentes consumidores. 

Para isso, alterna entre ligado (HIGH) e desligado (LOW) muito rapidamente. A relação entre o tempo do sinal ligado e o tempo total do ciclo é chamada *duty cycle*, sendo expresso em porcentagem e determinando a potência média entregue:

- 0% : sinal sempre LOW, sem energia
- 50% : sinal metade do tempo ligado, metade desligado, metade da potência máxima
- 100% : sinal sempre HIGH, fornecendo potência máxima

No Arduino, pinos específicos suportam PWM. No modelo Uno, por exemplo, são apenas os pinos marcados com ~ (3,5,6,9,10,11)

Você pode passar o valor da potência usando a função `analogWrite(pino, valor)`, sendo o valor sempre entre 0 e 255.
