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