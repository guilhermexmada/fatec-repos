int ledPino = 13;
void setup(){
    pinMode(ledPino, OUTPUT);
}
void loop(){
    digitalWrite(ledPino, HIGH);
    delay(1000);
    digitalWrite(ledPino, LOW);
    delay(1000);
}