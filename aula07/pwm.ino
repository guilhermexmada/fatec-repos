// Definir pinos
const int potenciometroPin = A0;
const int ledPin = 9;

void setup() {
    pinMode(ledPin, OUTPUT);
}

void loop() {
    // Ler o valor do potenciômetro (entre 0 e 1023)
    int valorPotenciometro = analogRead(potenciometroPin);

    // Mapear o valor do potenciômetro para o intervalo de PWM (0 a 255)
    int valorPWM = map(valorPotenciometro, 0, 1023, 0, 255);

    // Ajustar o brilho do LED
    analogWrite(ledPin, valorPWM);

    // Pequena pausa para estabilizar
    delay(10);
}