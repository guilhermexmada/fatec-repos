int sensor = 0;

void setup()
{
    Serial.begin(9600);
}

void loop()
{
    sensor = map(analogRead(A5), 0, 1023, 0, 100);

    // Serial.print para mostrar frases ou palavras
    Serial.print("Valor = ");
    Serial.println(sensor);

    delay(500);
}