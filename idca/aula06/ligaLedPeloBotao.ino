int led = 13;
int botao = 6;
int estadobotao;

void setup()
{
    pinMode(led, OUTPUT);
    pinMode(botao, INPUT);
}

void loop()
{
    estadobotao = digitalRead(botao);

    if (estadobotao == LOW)
    {
        digitalWrite(led, LOW);
    }
    else
    {
        digitalWrite(led, HIGH);
    }
}