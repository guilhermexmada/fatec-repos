# ICA - Aula 11

## Módulo Relé

Os pinos do Arduino são projetados apenas para enviar sinais de controle (comandos), e não para fornecer energia pesada, como por exemplo, altas correntes de 110V ou 220V.

O relé resolve isso funcionando como um interruptor controlado eletricamente: os sinais de comando do Arduino ligam ou desligam seu circuito interno, que por sua vez permite transferir uma corrente de alta tensão.

### Funcionamento interno

![Relé por dentro](image.png)

Por dentro, o relé possui um circuito interno que pode ser fechado ou aberto.

1. O sinal de 5V do Arduino energiza uma bobina do relé
2. A bobina cria um campo magnético
3. O magnetismo atrai uma alavanca de metal que muda o contato com os terminais do relé

Os pinos do relé são isolados fisicamente entre as partes de controle e potência:

- VCC -> alimentação do módulo (5V)
- GND -> terra (GND)
- IN -> pino que envia o sinal do Arduino

- COM -> terminal comum (energia entra)
- NO -> normalmente aberto (*normally open*)
- NC -> normalmente fechado (*normally closed*)

![Relé - pinos NO e NC](image-1.png)

### Programação no Arduino

Programar um relé é idêntico a programar um LED simples para acender.

```
int rele = 7;
pinMode(rele, OUTPUT);
digitalWrite(rele, HIGH);
```

**CUIDADO**: muitos módulos relé funcionam com lógica invertida, ou seja, são acionados por LOW e desativados por HIGH. Sempre teste seu componente antes de ligar em um aparelho de alta tensão.

![Tríade IOT](image-2.png)