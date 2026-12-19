# ICA - Aula 10

## Piezoelétrico e produção de som

Piezoelétrico é um componente que transforma sinais elétricos em vibrações mecânicas, produzindo som.

Pode ser usado para soar bipes, alarmes, melodias e outros sons indicadores.

### Cadeia do som

1. Arduino: execução do código
2. Sinal elétrico: impulso enviado pelo pino digital ao componente
3. Piezoelétrico: elemento interno do componente reage
4. Vibração: movimento mecânico acelerado inicia
5. Som: ondas sonoras emitidas pelo ar

### Espectro de frequência (Hertz)

A frequência indica quantas oscilações acontecem por segundo, sendo expressa em Hz. Ondas mais largas estão em menor frequência e produzem sons mais graves. Ondas mais curtas estão em maior frequência e produzem sons mais agudos.

### Programação no Arduino

Use a função `tone(pino, frequência)` para iniciar a frequência no pino desejado, por exemplo `tone(8,1000)`.

Já a função `noTone(pino)` interrompe a vibração e o som.