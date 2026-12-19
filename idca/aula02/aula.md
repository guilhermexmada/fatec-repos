# ICA - Aula 02

## Arquitetura de Sistemas Embarcados

Sistemas embarcados são dispositivos construídos com poucos recursos para atender necessidades específicas.

### Microcontrolador

![Imagem de microcontrolador](image.png)

Todo sistema embarcado precisa de um microcontrolador - uma espécie de computador completo, compacto e barato. Microcontroladores possuem interfaces para entrada e saída (GPIO/pinos) de conexões com dispositivos elétricos. 

Ao contrário de microprocessadores de uso geral, que são dedicados a periféricos de entrada e saída (mouse, teclado, monitor) e apenas processam informações, delegando funções como memória para outras peças, os microcontroladores atendem dispositivos como botões e relés e são capazes de realizar várias outras funções.

Por exemplo, um CPU comum necessita de pentes de RAM ou de HDs/SSDs para persistir informações. Já um Arduino possui memória própria, embora pequena.

Os pinos de input/output do microcontrolador podem ser analógicos ou digitais.

O microcontrolador necessita de alimentação elétrica através de uma fonte, sem necessidade de muita energia.

### Relé

![Imagem de relé](image-1.png)

Dispositivo que conecta-se aos pinos do microcontrolador. 

Funciona como um interruptor eletromecânico que permite ao sistema embarcado acionar cargas (corrente) muito maiores que a sua própria capacidade.

Por exemplo, você pode usar um relé em um Arduino que trabalha com 5V para controlar uma lâmpada de 220V sem que os dois circuitos de “misturem” eletricamente.

Quando os 2 pinos do relé conectados ao Arduino recebem uma carga baixa, uma bobina interior (enrolamento de fio metálico) é energizada e transforma-se num eletroímã, o que puxa uma haste de metal (interruptor) que liga um outro circuito que envolve outros 2 pinos (1 ligado à rede elétrica e outro ao dispositivo de alta carga)

### Alimentação

Um microcontrolador comum geralmente possui um baixíssimo consumo de energia. Uma bateria pode mantê-los funcionando por um bom tempo, sem necesidade de carga ou substituição.

### Interfaces de entrada e saída

Uma grande vantagem dos microcontroladores é integrar, no mesmo componente, diversas interfaces I/O.

As interfaces I/O (entrada e saída, *input* e *output*) são conhecidas como GPIO (*General Purpose Input Output*) que representam interfaces digitais simples (assumem valores 0 ou 1) e podem ser configuradas por software.

### Entradas analógicas

Também são comuns em microcontroladores, embora não apareçam em todos os modelos.

São entradas que podem receber uma tensão de entrada variável, que o software pode traduzir em um valor proporcional à tensão.

Um caso típico que serve como exemplo é a entrada analógica do Arduino, que pode
receber uma tensão entre 0 e 5 volts, que pode ser lida por software, resultando num 
valor inteiro de 10 bits, correspondendo a um número entre 0 e 1.023, diretamente 
proporcional à tensão de entrada. 

Entradas analógicas são úteis para receber informações de sensores analógicos, como
sensores de temperatura, pressão, umidade, entre outros.

## Arduino

Arduino não é um microcontrolador em si, mas uma **plataforma de desenvolvimento de sistemas embarcados livre e de baixo custo**.

Não está vinculado a um fabricante específico, embora a maioria dos modelos usem microcontroladores da *Atmel*.

As referências consideram, normalmente, *uma placa integrada com microcontrolador e suas interfaces de entrada/saída, alimentação e comunicação*.

O módulo mais comum é o Arduino Uno. A popularização desse e outros módulos trouxeram vantagens - os módulos ou *shields* começaram a ser produzidos e consumidos em larga escala, tornando-se muito acessíveis.

Alguns exemplos são:

- Sensor de corrente elétrica
- Sonar
- Detector de movimento
- Sensor de umidade do solo
- Sensor de temperatura
- Sensor de umidade do ar
- Sensor de gases inflamáveis
- Sensor de luminosidade
- Sensor infravermelho
