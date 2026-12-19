byte valordigitado;

void setup() {
    Serial.begin(9600);
}

void loop() {
    if (Serial.available()) {
        valordigitado = Serial.read();
        Serial.write(valordigitado);
    }
}