int pot = A5;
int led = 13;
int valmed = 0;

void setup()
{
    pinMode(led, OUTPUT);
}

void loop()
{
    valmed = analogRead(pot);

    digitalWrite(led, HIGH);
    delay(valmed);

    digitalWrite(led, LOW);
    delay(valmed);
}