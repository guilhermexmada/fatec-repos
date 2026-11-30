# ICA - Aula 06

## Trabalhando com Interruptor

Interruptor é um dispositivo com 2 estados possíveis, como uma lâmpada.

- Interruptor fechado (ligado): eletricidade passa, lâmpada acende
- Interruptor aberto (desligado): eletricidade não passa lâmpada apaga

Envolvendo programação com Arduino, os estados do interruptor são traduzidos em 1 (ligado) e 0 (desligado). Não necessariamente 0 representa 0V. Zero pode indicar uma voltagem tão baixa que o circuito entende como "desligado". 1 pode indicar uma voltagem alta e estável, que significa "ligado".

No computador, os interruptores manuais são basicamente milhões de transistores. 

### Transistor

Funciona como um interruptor que é "apertado" por um sinal elétrico. Usa a lógica seguinte:

- E (AND) : luz acende se os interruptores A e B estiverem ligados
- OU (OR) : luz acende se o interruptor A ou o B estiverem ligados

**CUIDADO**: a precisão da voltagem é importante. Se o circuito entrega exatamente 5V, uma voltagem de 4.8 ou 4.9 pode ser aceita, mas se repentinamente cair pela metade, o componente que consome a energia pode ficar confuso - não sabe se significa 0 ou 1, e começar a oscilar (um led piscando fracamente, por exemplo)

O componente também pode entrar em **estado flutuante**, quando a saída não está conectada nem ao 5V nem ao terra, seu fio pode captar as interferências no ar e começar a oscilar aleatoriamente.

### Resistores Pull-up e Pull-down (botões)

Para evitar que um circuito "flutue", engenheiros usam componentes chamados resistores de *pull-up* e *pull-down*.

Resistores de *pull-down* é um "caminho de segurança", pois liga o pino ao terra (0V) permanentemente - garante sempre um estado lógico de 0 ou falso. 

Quando o botão do resistor é pressionado, o pino liga ao 5V e ao terra - o que tem menor resistência ganha (geralmente 5V) e o estado lógico muda para 1 ou verdadeiro.

O *push button* é um resistor com 4 terminais/pernas.

Abaixo, o código para controlar um led usando o botão no Arduino.

```
int led = 13;
int botao = 6;
int estadobotao;

void setup()
{
    pinMode(led, OUTPUT);
    pinMode(botao, INPUT);
}

void loop()
{
    estadobotao = digitalRead(botao);

    if (estadobotao == LOW)
    {
        digitalWrite(led, LOW);
    }
    else
    {
        digitalWrite(led, HIGH);
    }
}
```

**Lógica Toggle** (de "alternância"): que apresenta o conceito de mudar o estado de um componente para seu oposto, quando ocorrer um comando.

Enquanto isso, resistores *pull-up* são inversos - quando "soltos", o estado é 1 (ligado), e quando "pressionados", o estado muda para 0 (desligado) - nesse caso, conecta-se com um pino de entrada e o pino terra (0V)

