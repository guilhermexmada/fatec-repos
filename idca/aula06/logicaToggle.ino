int led = 13;
int botao = 6;
int estadoLed = LOW;          // Memória: o LED começa desligado
int leituraAnterior = LOW;    // Memória: para saber como o botão estava antes

void setup() {
    pinMode(led, OUTPUT);
    pinMode(botao, INPUT);
}

void loop() {
    int leituraAtual = digitalRead(botao);

    if (leituraAtual == HIGH && leituraAnterior == LOW) {
        estadoLed = !estadoLed; // Inverte o estado: se era LOW vira HIGH, e vice-versa
        delay(50);
    }

    digitalWrite(led, estadoLed); // Aplica o estado memorizado ao LED
    leituraAnterior = leituraAtual; // Atualiza a memória para a próxima rodada do loop
}