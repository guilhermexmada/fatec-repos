int led = 13;
char tecla;

void setup() {
    Serial.begin(9600);
    pinMode(led, OUTPUT);
}

void loop() {
    tecla = Serial.read();

    if (tecla == 'L') {
        digitalWrite(led, HIGH);
        Serial.write(tecla);
    }

    delay(1000);
}